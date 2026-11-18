"""Double-angle geometry of a pencil on the regular 2^n-gon.

The conic is X Y = Z^2, parametrized by iota(u) = [u^2 : 1 : u].  Its centre is
[0 : 0 : 1].  A chord iota(a) iota(b) meets the centre if and only if b = -a.
Those are the fibres of the duplication map u |-> u^2.

Claims asserted, all exact:
  [P] the centre determinant equals a^2 - b^2;
  [P] on mu_N for N = 4, 8, 16, 32 that determinant vanishes if and only if
      the two points are antipodal;
  [P] the line through (x, U(x)) and (-x, U(-x)), with U(x) = u(x^2) + x v(x^2),
      takes the value u + s v at abscissa s, as an identity in Z[s, x, u, v]
      after clearing the denominator 2x;
  [X] on the square, k = 1, t = 2, the pencil u = (0, 0, 0, 1), v = (0, 1, 2, 0)
      has no vertex, exactly three bad challenges 0, 1/2, 1, and at z = 1/2 the
      error support is the chord {1, i}, whose centre determinant is 2;
  [X] that chord is not a union of fibres of x |-> x^{2^j} for any j >= 1, and
      3 is not the number of chords of any image polygon;
  [X] the minimal error supports at z = 0, 1/2, 1 are {-i}, {1, i} and {1, -1}.
      The last two meet at 1, so they are not fibres of one involution;
  [X] the monic locators are X + i, (X - 1)(X - i) and X^2 - 1.  Their coefficient
      matrix in degrees <= 2 has determinant -2i, so they are not collinear;
  [P] for N < 4 and 1 <= k < N, there are at most N sets of size k+1, hence at most N
      bad challenges;
  [X] on mu_4, RS[1], u = (0, 0, 1, 4), v = (0, 1, 2, 3) has no vertex and exactly six
      bad challenges, the distinct slopes, so the eliminant has degree 6 > 4;
  [P] for RS[1], u(x) + z v(x) = u(y) + z v(y) if and only if
      z = (u(x) - u(y)) / (v(y) - v(x)), whenever v(x) != v(y);
  [X] uniqueness fails: u = (0, 1, 0, 1), v = (0, 1, 2, 3) is vertex-free, and the
      pairs {1, -1} and {i, -i} both give z = 0;
  [P] twice the numerator of z(x,y) - z(-x,-y) equals the even/odd difference
      ((u(x)-u(-x))-(u(y)-u(-y)))((v(y)+v(-y))-(v(x)+v(-x)))
      - ((u(x)+u(-x))-(u(y)+u(-y)))((v(y)-v(-y))-(v(x)-v(-x)));
      both even, or both odd, makes that numerator zero;
  [X] vanishing for every pair is not that condition: u = (1, 1, 1, 1), v = (0, 1, 2, 3)
      has every numerator zero, and no invertible recombination is both even or both odd;
  [P] twice the numerator equals minus the determinant of the increment vectors
      (Δ_o u, Δ_e u) and (Δ_o v, Δ_e v), so it vanishes for every pair if and only if
      those vectors are parallel;
  [T] with v = (0, 1, 2, 3): u = (1, 1, 1, 1) has every u-increment 0; u = (0, 1, 0, 1)
      has numerator 4 at x = 1, y = -i, while both fibres have slope 0; u = (0, 0, 1, 4)
      has numerator 3 at x = 1, y = i;
  [X] withdrawn: for u = (1, 0, -1, 0), v = (0, 1, 0, -1) the pair increments are
      parallel and every numerator is 0; the vectors (2, 0) and (0, 2) are not pair
      increments;
  [T] mu_4 has 4 orbits of unordered pairs under (x, y) -> (-x, -y).  The constant
      pencil has 1 challenge.  The even pencil u = (0, 1, 0, 1), v = (0, 1, 2, 3)
      has the same 4 orbits and numerator 4, so the orbit bound is not claimed for it;
  [X] u = (0, 1, 0, 1), v = (1, 0, 1, 0) is both even, so every increment determinant
      is 0, and each fibre is a vertex, so every challenge is bad;
  [P] if every increment determinant vanishes and no pair is a vertex, each orbit
      contributes at most one slope, so the number of bad challenges is at most the
      number of orbits.  One vanishing denominator, with the antipodal denominator
      nonzero, forces a vertex.  The constant pencil has 1 challenge and 4 orbits;
  [X] common vanishing fails: u = (1, 0, -1, 0), v = (0, 1, 0, -1) is vertex-free, and
      on the fibre {1, -1} the denominator is 0 while the numerator is 2;
  [X] on mu_8, RS[4], the degree-2 locator of {1, zeta} against the indicators of zeta^2
      and zeta^3 has both key rows of Lambda star b nonzero and wedge (2, -2, 2, -2),
      so a nonzero Lambda star b gives no challenge;
  [X] on the octagon, k = 4, t = 2, u the indicator of {1, zeta}, v the exponent,
      the only bad chord is {1, zeta}, at z = 0, with codeword 0.  The coefficient
      matrix of that chord has a 20 x 20 minor equal to 4096, so the solution is
      unique over Z[1/2].  Every other chord is inconsistent over Q.  The support
      is not a union of fibres of any positive double-angle iterate.  One challenge
      is not the number of chords of the square image.  Both syndrome vectors are
      nonzero at frequencies 0, 1, 2 and 3, so the pencil is not a parity sector.
Runtime: under a second.
"""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def bareiss(M):
    n = len(M)
    A = [list(map(int, row)) for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    A[k], A[i] = A[i], A[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[k][k] * A[i][j] - A[i][k] * A[k][j]
                if num % prev:
                    raise SystemExit("bareiss division")
                A[i][j] = num // prev
        prev = A[k][k]
    return sign * A[-1][-1]


assert bareiss([[1, 2], [3, 4]]) == -2
assert bareiss([[2, 0, 1], [0, 3, 0], [1, 0, 4]]) == 21


def pmul(p, q):
    r = {}
    for (e1, f1), c1 in p.items():
        for (e2, f2), c2 in q.items():
            key = (e1 + e2, f1 + f2)
            r[key] = r.get(key, 0) + c1 * c2
    return {k: v for k, v in r.items() if v}


def padd(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


def pscale(p, s):
    return {k: s * v for k, v in p.items() if s * v}


A2 = {(2, 0): 1}
B2 = {(0, 2): 1}
ONE = {(0, 0): 1}
AA = {(1, 0): 1}
BB = {(0, 1): 1}
ZERO = {}
# centre matrix, rows (a^2, 1, a), (b^2, 1, b), (0, 0, 1)
M = [[A2, ONE, AA], [B2, ONE, BB], [ZERO, ZERO, ONE]]
det = {}
for perm in ((0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (1, 0, 2), (2, 1, 0)):
    sgn = 1 if perm in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
    term = ONE
    for row, col in enumerate(perm):
        term = pmul(term, M[row][col])
    det = padd(det, pscale(term, sgn))
assert det == {(2, 0): 1, (0, 2): -1}


def antipodal(a, b, N):
    return (b - a) % N == N // 2


for N in (4, 8, 16, 32):
    for a, b in combinations(range(N), 2):
        vanishes = (2 * (a - b)) % N == 0
        assert vanishes == antipodal(a, b, N)


# Fold identity in Z[s, x, u, v]: 2x(u - x v) + (s + x)(2 x v) - 2x(u + s v) = 0.
# Monomials (es, ex, eu, ev).
def fmul(p, q):
    r = {}
    for (a1, b1, c1, d1), c in p.items():
        for (a2, b2, c2, d2), e in q.items():
            key = (a1 + a2, b1 + b2, c1 + c2, d1 + d2)
            r[key] = r.get(key, 0) + c * e
    return {k: v for k, v in r.items() if v}


def fadd(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


S = {(1, 0, 0, 0): 1}
X = {(0, 1, 0, 0): 1}
U = {(0, 0, 1, 0): 1}
V = {(0, 0, 0, 1): 1}
TWO_X = {(0, 1, 0, 0): 2}
# u - x v
u_minus = fadd(U, {(0, 1, 0, 1): -1})
# 2 x v
two_x_v = {(0, 1, 0, 1): 2}
# (s + x) * 2 x v
sx = fadd(S, X)
cleared = fadd(fmul(TWO_X, u_minus), fmul(sx, two_x_v), fmul({(0, 1, 0, 0): -2}, fadd(U, fmul(S, V))))
assert cleared == {}


def saturated(support, N, j):
    step = N >> j
    return all((e + step) % N in support for e in support)


# --- the square ---
u4 = (0, 0, 0, 1)
v4 = (0, 1, 2, 0)
# not a single word modulo constants: (u - c1) = λ (v - c2) forces 1 = 2 on the middle two entries
assert all(not (u4[a] == u4[b] and v4[a] == v4[b]) for a, b in combinations(range(4), 2))
zs = {}
for a, b in combinations(range(4), 2):
    dv = v4[a] - v4[b]
    if dv == 0:
        assert u4[a] != u4[b]
        continue
    z = Fraction(u4[b] - u4[a], dv)
    vals = tuple(u4[i] + z * v4[i] for i in range(4))
    level = tuple(i for i in range(4) if vals[i] == vals[a])
    zs.setdefault(z, []).append(level)
assert set(zs) == {Fraction(0), Fraction(1, 2), Fraction(1)}
word = tuple(u4[i] + Fraction(1, 2) * v4[i] for i in range(4))
assert word == (0, Fraction(1, 2), 1, 1)
agree = tuple(i for i in range(4) if word[i] == 1)
assert agree == (2, 3)
error = tuple(i for i in range(4) if i not in agree)
assert error == (0, 1)
assert all(not saturated(error, 4, j) for j in (1, 2))
assert all(not saturated(agree, 4, j) for j in (1, 2))


def gmul(p, q):
    a, b = p
    c, d = q
    return (a * c - b * d, a * d + b * c)


def centre_det(a, b):
    a2 = gmul(a, a)
    b2 = gmul(b, b)
    return (a2[0] - b2[0], a2[1] - b2[1])


# error chord {1, i} and agreement chord {-1, -i}; both miss the centre
assert centre_det((1, 0), (0, 1)) == (2, 0)
assert centre_det((-1, 0), (0, -1)) == (2, 0)
assert len(zs) == 3
assert comb(4, 2) == 6 and comb(2, 2) == 1 and comb(1, 2) == 0
assert len(zs) not in (6, 1, 0)


def minimal_error(z):
    vals = [u4[i] + z * v4[i] for i in range(4)]
    best = None
    for c in set(vals):
        disagree = tuple(i for i in range(4) if vals[i] != c)
        if best is None or len(disagree) < len(best):
            best = disagree
    return best


# exponents 0, 1, 2, 3 are the points 1, i, -1, -i
assert minimal_error(Fraction(0)) == (3,)
assert minimal_error(Fraction(1, 2)) == (0, 1)
assert minimal_error(Fraction(1)) == (0, 2)
assert set(minimal_error(Fraction(1, 2))) & set(minimal_error(Fraction(1))) == {0}


def gadd(p, q):
    return (p[0] + q[0], p[1] + q[1])


def gneg(p):
    return (-p[0], -p[1])


def locator(indices):
    """Monic product (X - point), coefficients of X^0, X^1, ... in Q(i)."""
    pts = ((1, 0), (0, 1), (-1, 0), (0, -1))
    coeffs = [(1, 0)]
    for idx in indices:
        nxt = [(0, 0)] * (len(coeffs) + 1)
        for j, c in enumerate(coeffs):
            nxt[j + 1] = gadd(nxt[j + 1], c)
            nxt[j] = gadd(nxt[j], gmul(c, gneg(pts[idx])))
        coeffs = nxt
    return coeffs


def pad3(coeffs):
    return coeffs + [(0, 0)] * (3 - len(coeffs))


# rows are coefficients of X^0, X^1, X^2
rows_L = [pad3(locator(minimal_error(z))) for z in (Fraction(0), Fraction(1, 2), Fraction(1))]
assert rows_L[0] == [(0, 1), (1, 0), (0, 0)]
assert rows_L[1] == [(0, 1), (-1, -1), (1, 0)]
assert rows_L[2] == [(-1, 0), (0, 0), (1, 0)]


def gdet3(M):
    a, b, c = M
    # det = a0(b1 c2 - b2 c1) - a1(b0 c2 - b2 c0) + a2(b0 c1 - b1 c0)
    return gadd(
        gadd(
            gmul(a[0], gadd(gmul(b[1], c[2]), gneg(gmul(b[2], c[1])))),
            gneg(gmul(a[1], gadd(gmul(b[0], c[2]), gneg(gmul(b[2], c[0]))))),
        ),
        gmul(a[2], gadd(gmul(b[0], c[1]), gneg(gmul(b[1], c[0])))),
    )


assert gdet3(rows_L) == (0, -2)


# Degree of the eliminant.  A challenge is bad when u + z v agrees with a polynomial of
# degree < k on at least k + 1 points.  For k = 1 that is a repeated value.
assert comb(2, 2) <= 2 and comb(3, 2) <= 3 and comb(3, 3) <= 3 and comb(4, 2) == 6
u_ex = (0, 0, 1, 4)
v_ex = (0, 1, 2, 3)
assert all(not (u_ex[a] == u_ex[b] and v_ex[a] == v_ex[b]) for a, b in combinations(range(4), 2))
slopes = set()
for a, b in combinations(range(4), 2):
    z = Fraction(u_ex[b] - u_ex[a], v_ex[a] - v_ex[b])
    vals = [u_ex[i] + z * v_ex[i] for i in range(4)]
    assert len([c for c in vals if c == vals[a]]) == 2
    slopes.add(z)
assert slopes == {Fraction(0), Fraction(-1, 2), Fraction(-4, 3), Fraction(-1), Fraction(-2), Fraction(-3)}
assert len(slopes) == 6


# RS[1].  Agreement of a pair is the slope, and two pairs may share it with no vertex.
def slope(u, v, a, b):
    return Fraction(u[a] - u[b], v[b] - v[a])


u_sl = (0, 1, 0, 1)
v_sl = (0, 1, 2, 3)
assert len(set(v_sl)) == 4
assert all(not (u_sl[a] == u_sl[b] and v_sl[a] == v_sl[b]) for a, b in combinations(range(4), 2))
assert slope(u_sl, v_sl, 0, 2) == 0 and slope(u_sl, v_sl, 1, 3) == 0
word0 = [u_sl[i] + 0 * v_sl[i] for i in range(4)]
assert word0 == [0, 1, 0, 1]
assert word0[0] == word0[2] and word0[1] == word0[3] and word0[0] != word0[1]
# the same pencil repeats z = -1 on the other pairing
assert slope(u_sl, v_sl, 0, 1) == -1 and slope(u_sl, v_sl, 2, 3) == -1
word1 = [u_sl[i] - v_sl[i] for i in range(4)]
assert word1 == [0, 0, -2, -2]


# Numerator of z(x,y) - z(-x,-y).  Values a,b,c,d are u at x,y,-x,-y,
# and p,q,r,s are v at those points.  Antipode on mu_4 is the shift by 2.
def raw_num(a, b, c, d, p, q, r, s):
    return (a - b) * (s - r) - (c - d) * (q - p)


def twice_factored(a, b, c, d, p, q, r, s):
    return ((a - c) - (b - d)) * ((q + s) - (p + r)) - ((a + c) - (b + d)) * ((q - s) - (p - r))


for i in range(4):
    for j in range(4):
        uu = [0, 0, 0, 0]
        vv = [0, 0, 0, 0]
        uu[i] = 1
        vv[j] = 1
        assert twice_factored(*uu, *vv) == 2 * raw_num(*uu, *vv)
assert u_sl[0] - u_sl[2] == 0 and u_sl[1] - u_sl[3] == 0
assert v_sl[2] - v_sl[0] == 2 and v_sl[3] - v_sl[1] == 2
assert raw_num(u_ex[0], u_ex[1], u_ex[2], u_ex[3], v_ex[0], v_ex[1], v_ex[2], v_ex[3]) == 3
for uu, vv in (((0, 1, 0, 1), (1, 2, 1, 2)), ((1, 2, -1, -2), (3, -1, -3, 1))):
    assert all(
        raw_num(uu[x], uu[y], uu[(x + 2) % 4], uu[(y + 2) % 4], vv[x], vv[y], vv[(x + 2) % 4], vv[(y + 2) % 4]) == 0
        for x, y in combinations(range(4), 2)
    )
u_c = (1, 1, 1, 1)
v_c = (0, 1, 2, 3)
assert all(
    raw_num(u_c[x], u_c[y], u_c[(x + 2) % 4], u_c[(y + 2) % 4], v_c[x], v_c[y], v_c[(x + 2) % 4], v_c[(y + 2) % 4]) == 0
    for x, y in combinations(range(4), 2)
)
assert all(v_c[i] != v_c[j] for i, j in combinations(range(4), 2))


def span_word(p, q):
    return tuple(p * u_c[i] + q * v_c[i] for i in range(4))


assert span_word(1, 0) == (1, 1, 1, 1) and span_word(0, 1) == (0, 1, 2, 3)
assert span_word(3, -2) == tuple(3 * span_word(1, 0)[i] - 2 * span_word(0, 1)[i] for i in range(4))
# (p, p+q, p+2q, p+3q) is even iff q = 0, and odd iff p = q = 0
assert span_word(1, 0)[0] - span_word(1, 0)[2] == 0
assert (span_word(0, 1)[0] - span_word(0, 1)[2], span_word(0, 1)[1] - span_word(0, 1)[3]) == (-2, -2)
assert (span_word(1, 0)[0] + span_word(1, 0)[2], span_word(1, 0)[1] + span_word(1, 0)[3]) == (2, 2)
assert (span_word(0, 1)[0] + span_word(0, 1)[2], span_word(0, 1)[1] + span_word(0, 1)[3]) == (2, 4)


def increments(f):
    """Odd and even increments on the two antipodal orbits of mu_4."""
    return (f[0] - f[2], f[1] - f[3]), (f[0] + f[2], f[1] + f[3])


def proportional(u, v):
    """True iff some constants make the shifted increment vectors proportional.

    On mu_4 there are two antipodal orbits.  A relation alpha, beta, not both zero,
    has to kill the odd increments, and alpha*ue + beta*ve must take the same value
    on both orbits: that common value is alpha*c_u + beta*c_v.
    """
    uo, ue = increments(u)
    vo, ve = increments(v)
    if uo == (0, 0) and vo == (0, 0):
        # one linear condition on (alpha, beta), so a nontrivial relation exists
        return True
    kernel = []
    for alpha, beta in ((vo[0], -uo[0]), (vo[1], -uo[1]), (1, 0), (0, 1)):
        if (alpha, beta) == (0, 0):
            continue
        if alpha * uo[0] + beta * vo[0] == 0 and alpha * uo[1] + beta * vo[1] == 0:
            kernel.append((alpha, beta))
    return any(alpha * ue[0] + beta * ve[0] == alpha * ue[1] + beta * ve[1] for alpha, beta in kernel)


assert increments(u_c) == ((0, 0), (2, 2))
assert proportional(u_c, v_c)
assert increments(u_sl) == ((0, 0), (0, 2))
assert increments(v_sl)[0] == (-2, -2)
assert not proportional(u_sl, v_sl)
assert raw_num(u_sl[0], u_sl[3], u_sl[2], u_sl[1], v_sl[0], v_sl[3], v_sl[2], v_sl[1]) == 4
assert increments(u_ex)[0] == (-1, -4)
assert not proportional(u_ex, v_ex)
u_od = (1, 0, -1, 0)
v_od = (0, 1, 0, -1)
assert increments(u_od) == ((2, 0), (0, 0)) and increments(v_od) == ((0, 2), (0, 0))
assert not proportional(u_od, v_od)
assert all(
    raw_num(u_od[x], u_od[y], u_od[(x + 2) % 4], u_od[(y + 2) % 4], v_od[x], v_od[y], v_od[(x + 2) % 4], v_od[(y + 2) % 4])
    == 0
    for x, y in combinations(range(4), 2)
)
assert all(not (u_od[i] == u_od[j] and v_od[i] == v_od[j]) for i, j in combinations(range(4), 2))
assert v_od[0] == v_od[2] == 0 and u_od[0] - u_od[2] == 2


def pair_inc(f, x, y):
    xo, yo = (x + 2) % 4, (y + 2) % 4
    return (f[x] - f[xo] - (f[y] - f[yo]), f[x] + f[xo] - (f[y] + f[yo]))


def num_at(u, v, x, y):
    xo, yo = (x + 2) % 4, (y + 2) % 4
    return raw_num(u[x], u[y], u[xo], u[yo], v[x], v[y], v[xo], v[yo])


def inc_det(u, v, x, y):
    pu, pv = pair_inc(u, x, y), pair_inc(v, x, y)
    return pu[0] * pv[1] - pu[1] * pv[0]


for uu, vv in ((u_c, v_c), (u_sl, v_sl), (u_ex, v_ex), (u_od, v_od)):
    for x, y in combinations(range(4), 2):
        assert 2 * num_at(uu, vv, x, y) == -inc_det(uu, vv, x, y)
assert all(pair_inc(u_c, x, y) == (0, 0) for x, y in combinations(range(4), 2))
assert pair_inc(u_sl, 0, 3) == (0, -2) and pair_inc(v_sl, 0, 3) == (-4, -2)
assert num_at(u_sl, v_sl, 0, 3) == 4
assert slope(u_sl, v_sl, 0, 2) == 0 and slope(u_sl, v_sl, 1, 3) == 0
assert slope(u_sl, v_sl, 0, 3) == Fraction(-1, 3) and slope(u_sl, v_sl, 2, 1) == 1
assert pair_inc(u_ex, 0, 1) == (3, -3) and pair_inc(v_ex, 0, 1) == (0, -2)
assert num_at(u_ex, v_ex, 0, 1) == 3
assert all(pair_inc(u_od, x, y)[1] == 0 and pair_inc(v_od, x, y)[1] == 0 for x, y in combinations(range(4), 2))
orbits = {
    frozenset((frozenset((a, b)), frozenset(((a + 2) % 4, (b + 2) % 4))))
    for a, b in combinations(range(4), 2)
}
assert len(orbits) == 4
assert {slope(u_c, v_c, a, b) for a, b in combinations(range(4), 2)} == {Fraction(0)}
# same four orbits for the even pencil; its numerator 4 blocks the hypothesis
assert len(orbits) == 4 and num_at(u_sl, v_sl, 0, 3) == 4
u_vx = (0, 1, 0, 1)
v_vx = (1, 0, 1, 0)
assert all(inc_det(u_vx, v_vx, x, y) == 0 for x, y in combinations(range(4), 2))
assert u_vx[0] == u_vx[2] and v_vx[0] == v_vx[2]
assert u_vx[1] == u_vx[3] and v_vx[1] == v_vx[3]
assert u_vx[0] * v_vx[1] - u_vx[1] * v_vx[0] == -1
for z in (Fraction(0), Fraction(1), Fraction(2), Fraction(1, 2), Fraction(-3)):
    word = [u_vx[i] + z * v_vx[i] for i in range(4)]
    assert word[0] == word[2] and word[1] == word[3]


def cleared(ux, uy, umx, umy, vx, vy, vmx, vmy):
    return (ux - uy) * (vmy - vmx) - (umx - umy) * (vy - vx)


# one denominator zero: the cleared numerator is -(u(-x)-u(-y))*(v(y)-v(x))
assert all(
    cleared(a, b, c, d, p, q, r, r) == -(c - d) * (q - p)
    for a, b, c, d, p, q, r in product(range(2), repeat=7)
)
assert all(v_c[i] != v_c[j] for i, j in combinations(range(4), 2))
assert len({slope(u_c, v_c, a, b) for a, b in combinations(range(4), 2)}) == 1
for a, b in combinations(range(4), 2):
    assert slope(u_c, v_c, a, b) == slope(u_c, v_c, (a + 2) % 4, (b + 2) % 4)


# --- the octagon, regular representation of Q(zeta_8) = Q[t]/(t^4 + 1) ---
def cmul(a, b):
    c = [0, 0, 0, 0]
    for i in range(4):
        if not a[i]:
            continue
        for j in range(4):
            if not b[j]:
                continue
            k = i + j
            if k < 4:
                c[k] += a[i] * b[j]
            else:
                c[k - 4] -= a[i] * b[j]
    return tuple(c)


ONE4 = (1, 0, 0, 0)


def zeta_pow(j):
    j %= 8
    e = [ONE4, (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    return e[j] if j < 4 else tuple(-x for x in e[j - 4])


def xpow(j, e):
    r = ONE4
    x = zeta_pow(j)
    for _ in range(e):
        r = cmul(r, x)
    return r


def chord_matrix(T):
    """24 x 21 integer matrix.  Columns 0..19 are (c0, c1, c2, c3, z) in the basis,
    column 20 is the indicator of {0, 1}.  Equations on the complement of T."""
    rows = []
    for i in range(8):
        if i in T:
            continue
        block = [[0] * 21 for _ in range(4)]
        for e in range(4):
            pe = xpow(i, e)
            for t in range(4):
                bt = tuple(1 if s == t else 0 for s in range(4))
                prod = cmul(bt, pe)
                for r in range(4):
                    block[r][4 * e + t] = prod[r]
        for t in range(4):
            bt = tuple(1 if s == t else 0 for s in range(4))
            prod = cmul(bt, ONE4)
            for r in range(4):
                block[r][16 + t] = -i * prod[r]
        if i in (0, 1):
            block[0][20] = 1
        rows.extend(block)
    return rows


def rank_of(rows, ncol):
    A = [[Fraction(x) for x in row[:ncol]] for row in rows]
    m = len(A)
    rank = 0
    chosen = []
    ids = list(range(m))
    for col in range(ncol):
        piv = next((r for r in range(rank, m) if A[r][col] != 0), None)
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        ids[rank], ids[piv] = ids[piv], ids[rank]
        pv = A[rank][col]
        A[rank] = [x / pv for x in A[rank]]
        for r in range(m):
            if r != rank and A[r][col]:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[rank][c] for c in range(ncol)]
        chosen.append(ids[rank])
        rank += 1
    return rank, chosen


bad = []
for T in combinations(range(8), 2):
    rows = chord_matrix(T)
    rk, idx = rank_of(rows, 20)
    rk_aug, _ = rank_of(rows, 21)
    if T == (0, 1):
        assert rk == 20 and rk_aug == 20
        minor = [rows[i][:20] for i in idx]
        assert bareiss(minor) == 4096
        # z = 0, codeword 0 reproduces the indicator on the complement
        assert all(rows[r][20] == 0 for r in range(len(rows)))
    else:
        assert rk_aug == rk + 1
        bad.append(T)
assert len(bad) == 27
assert all(not saturated((0, 1), 8, j) for j in (1, 2, 3))
# centre determinant at (1, zeta) is 1 - zeta^2 = (1, 0, -1, 0); its field norm is 4
elem = (1, 0, -1, 0)
cols = []
for t in range(4):
    bt = tuple(1 if s == t else 0 for s in range(4))
    cols.append(cmul(elem, bt))
norm = bareiss([[cols[j][i] for j in range(4)] for i in range(4)])
assert norm == 4
# syndromes of the indicator and of the exponent, frequencies 0,1,2,3: none vanish
def synd(m, weight):
    s = (0, 0, 0, 0)
    for j in range(8):
        w = zeta_pow(m * j)
        s = tuple(s[t] + weight(j) * w[t] for t in range(4))
    return s
for m in range(4):
    assert synd(m, lambda j: 1 if j in (0, 1) else 0) != (0, 0, 0, 0)
    assert synd(m, lambda j: j) != (0, 0, 0, 0)
assert synd(0, lambda j: j) == (28, 0, 0, 0)
assert synd(1, lambda j: j) == (-4, -4, -4, -4)
assert comb(8, 2) == 28 and comb(4, 2) == 6 and comb(2, 2) == 1
assert 1 not in (28, 6)


def cadd(a, b):
    return tuple(a[i] + b[i] for i in range(4))


def csmul(s, a):
    return tuple(s * a[i] for i in range(4))


def power_sum(weight, j):
    s = (0, 0, 0, 0)
    for m in range(8):
        if weight[m]:
            s = cadd(s, csmul(weight[m], zeta_pow(j * m)))
    return s


# degree-2 locator of {1, zeta}; c = 2 rows on RS[4]
lam8 = (zeta_pow(1), cadd(csmul(-1, zeta_pow(0)), csmul(-1, zeta_pow(1))), ONE4)
assert lam8 == ((0, 1, 0, 0), (-1, -1, 0, 0), (1, 0, 0, 0))


def key_rows(weight):
    s = {j: power_sum(weight, j) for j in range(1, 5)}
    rows = []
    for r in range(2):
        acc = (0, 0, 0, 0)
        for i, coef in enumerate(lam8):
            acc = cadd(acc, cmul(coef, s[r + 1 + i]))
        rows.append(acc)
    return rows


ind = lambda p: tuple(1 if m == p else 0 for m in range(8))
rows_a = key_rows(ind(2))
rows_b = key_rows(ind(3))
assert rows_a == [(1, 1, -1, 1), (1, -1, 1, 1)]
assert rows_b == [(-1, 1, 1, 1), (-1, -1, -1, -1)]
wedge = cadd(cmul(rows_a[0], rows_b[1]), csmul(-1, cmul(rows_a[1], rows_b[0])))
assert wedge == (2, -2, 2, -2)

print("PASS")
