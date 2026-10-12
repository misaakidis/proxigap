"""o026qr -- the committee sum is a moment: over F2 the five-point sum sigma5 collapses to a 2 x 2 Hankel of centred odd moments
(Kummer note section 27.8, "The committee sum is a moment").

Conventions of o026qn/o026qo.  Over F2, u = x + 1/x, y_k = Box_k(x) = sum_{|i| <= (k-1)/2} x^i in F2[u] (k odd), eta_k = x^k + x^-k = u y_k^2,
sigma5(K) = sum_{|B|=5} prod_{a<b in B} (y_a + y_b) for a set K of N chiral points (k = 1 mod 4).  q_m = sum_{a in K} y_a^m; for N odd the
centred points are w_a = y_a + ybar, ybar = sum_a y_a (so w_a = sum_{c != a} (y_a + y_c)), and P_m = sum_a w_a^m.

Claims.
  (1) [P] Frobenius-Andreief collapse.  Over Z, sum_{|B|=5} Vand(z_B)^2 = det[p_{i+j}(z)]_{0<=i,j<=4} (Cauchy-Binet / Andreief).  Reduce mod 2:
          Vand^2 is the Frobenius image of Vand, p_0 = N, p_{2m} = p_m^2.  With a, b, c, d = p_1, p_3, p_5, p_7 and p_0 = 1 the determinant is
          Phi^2 with
              Phi = a^10 + a^7 b + a^5 c + a^3 d + a^2 b c + a b^3 + b d + c^2,
          and with p_0 = 0 it is 0.  Since squaring is injective on F2[u]:  sigma5 = Phi(q_1, q_3, q_5, q_7) for N odd, and sigma5 = 0 for N
          even (Theorem C2's first half re-derived).  Checked symbolically below (own F2 polynomial arithmetic).
  (2) [P] Phi is the odd Newton relation R_3 of notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md section 13.2 reduced mod 2
          (R_3 = p1^10 - 15 p1^7 p3 + 63 p1^5 p5 - 225 p1^3 p7 + 315 p1^2 p3 p5 - 175 p1 p3^3 + 225 p3 p7 - 189 p5^2).
  (3) [P] Centred form.  sum_B Vand(y_B) is translation invariant; translating by ybar makes p_1 = 0 (N odd), so
              sigma5 = P_3 P_7 + P_5^2 = det[[P_3, P_5], [P_5, P_7]]
                     = sum_{a<b} (w_a w_b)^3 (w_a + w_b)^4          (X^7 Y^3 + X^3 Y^7 = X^3 Y^3 (X + Y)^4, sum_a w_a^10 = P_5^2)
                     = P_3^2 * Var_nu,  nu = sum_a w_a^3 delta_{w_a^2}  (mass P_3, mean P_5/P_3, second moment P_7).
          Five-body committee sum = two-body sum in the centre-of-mass frame; w_a is the spring force on a.  Checked against the direct
          committee sum on 46 random sets with N = 5, 7, 9, 11.
  (4) [P] Dilation form.  In characteristic 2, y_{ea} = y_a * Box_e(x^a), so the power sums are one-body sums over dilated sets
          Y_e = sum_{a in K} y_{ea}:  q_1 = Y_1, q_3 = (Y_1 + Y_3)/u, q_5 = (Y_3 + Y_5)/u^2, q_7 = (Y_1 + Y_3 + Y_5 + Y_7)/u^3.
          So sigma5 is a fixed polynomial in four one-body sums over K, 3K, 5K, 7K; at x = zeta_2n, dilation by odd e is the Galois element
          zeta -> zeta^e, so all four are Galois conjugates of the one trace alpha = sum_{a in K} (zeta^a + zeta^-a) (odd harmonics), the even
          harmonics being folded (level n/2) data.  Checked on the same sets.
  (5) [P] Mod 4.  With p_{2m} = p_m^2 - 2 E_m exactly (E_m = e_2(z^m)), det[p_{i+j}] = N * Phi(p_1, p_3, p_5, p_7)^2 mod 4 identically in
          a, b, c, d, E_1..E_4 for N = 1, 3 mod 4: the pair corrections E_m drop out, and N = 1 - 2c_N mod 4 is the factor of the Witt split
          (o026qp claims 7-8).  Checked symbolically.
  (6) [P] / [T] Ties.  Over F2 every leading coefficient is 1, so when 2 ord P_5 = ord P_3 + ord P_7 the two terms cancel and
          ord sigma5 > 2 ord P_5; [T] this tie is the common case (typically ord P_3, P_5, P_7 = r+3, r+5, r+7 with r = 1 or 3): the depth of
          sigma5 is the cost of a second centring.
Runtime: about 35 s.  The prize is not proved.
"""
import random
import time
from itertools import combinations

T0 = time.time()


# ---------- F2[u] as Python ints ----------
def mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pw(x, m):
    p = 1
    for _ in range(m):
        p = mul(p, x)
    return p


def ordu(a):
    return (a & -a).bit_length() - 1 if a else 10 ** 9


_D = {0: 0, 1: 2}


def dick(i):
    for j in range(2, i + 1):
        if j not in _D:
            _D[j] = mul(2, _D[j - 1]) ^ _D[j - 2]
    return _D[i]


def y(k):
    r = 1
    for i in range(1, (abs(k) - 1) // 2 + 1):
        r ^= dick(i)
    return r


def sigma5(K):
    Y = [y(k) for k in K]
    s = 0
    for B in combinations(range(len(K)), 5):
        p = 1
        for i, j in combinations(B, 2):
            p = mul(p, Y[i] ^ Y[j])
        s ^= p
    return s


def phi(a, b, c, d):
    m = lambda *xs: __import__('functools').reduce(mul, xs, 1)
    return (pw(a, 10) ^ m(pw(a, 7), b) ^ m(pw(a, 5), c) ^ m(pw(a, 3), d) ^ m(a, a, b, c) ^ m(a, pw(b, 3)) ^ m(b, d) ^ m(c, c))


# ---------- multivariate polynomials over Z/M as dicts ----------
def padd(f, g, M):
    h = dict(f)
    for k, v in g.items():
        h[k] = (h.get(k, 0) + v) % M
    return {k: v for k, v in h.items() if v}


def pmul(f, g, M):
    h = {}
    for k1, v1 in f.items():
        for k2, v2 in g.items():
            k = tuple(i + j for i, j in zip(k1, k2))
            h[k] = (h.get(k, 0) + v1 * v2) % M
    return {k: v for k, v in h.items() if v}


def pconst(c, nv, M):
    return {(0,) * nv: c % M} if c % M else {}


def pvar(i, nv):
    e = [0] * nv
    e[i] = 1
    return {tuple(e): 1}


def pdet(Mx, M):
    n = len(Mx)
    if n == 1:
        return Mx[0][0]
    r = {}
    for j in range(n):
        if Mx[0][j]:
            sub = [row[:j] + row[j + 1:] for row in Mx[1:]]
            t = pmul(Mx[0][j], pdet(sub, M), M)
            if j % 2:
                t = {k: (-v) % M for k, v in t.items()}
            r = padd(r, t, M)
    return r


def hankel_power_sums(nv, M, p0, E=None):
    a, b, c, d = (pvar(i, nv) for i in range(4))
    p = {0: pconst(p0, nv, M), 1: a, 3: b, 5: c, 7: d}
    sq = lambda f: pmul(f, f, M)
    m2 = lambda i: {k: (-2 * v) % M for k, v in pvar(i, nv).items()}
    if E is None:
        p[2], p[4], p[6], p[8] = sq(a), sq(sq(a)), sq(b), sq(sq(sq(a)))
    else:
        p[2] = padd(sq(a), m2(E[0]), M)
        p[4] = padd(sq(p[2]), m2(E[1]), M)
        p[6] = padd(sq(b), m2(E[2]), M)
        p[8] = padd(sq(p[4]), m2(E[3]), M)
    return pdet([[p[i + j] for j in range(5)] for i in range(5)], M)


def phi_poly(nv, M):
    mono = [(10, 0, 0, 0), (7, 1, 0, 0), (5, 0, 1, 0), (3, 0, 0, 1), (2, 1, 1, 0), (1, 3, 0, 0), (0, 1, 0, 1), (0, 0, 2, 0)]
    return {m + (0,) * (nv - 4): 1 for m in mono}


# (1) symbolic collapse over F2
H1 = hankel_power_sums(4, 2, 1)
Ph = phi_poly(4, 2)
assert H1 == pmul(Ph, Ph, 2), 'Frobenius-Andreief collapse'
assert hankel_power_sums(4, 2, 0) == {}, 'even N: det vanishes'
print('(1) det[p_{i+j}] over F2 = Phi^2 (p_0 = 1), = 0 (p_0 = 0); Phi has 8 monomials [%.0f s]' % (time.time() - T0))

# (2) Phi = R_3 mod 2
R3 = {(10, 0, 0, 0): 1, (7, 1, 0, 0): -15, (5, 0, 1, 0): 63, (3, 0, 0, 1): -225, (2, 1, 1, 0): 315, (1, 3, 0, 0): -175,
      (0, 1, 0, 1): 225, (0, 0, 2, 0): -189}
assert {k: v % 2 for k, v in R3.items() if v % 2} == Ph
print('(2) Phi = R_3 (odd Newton relation, THE_IMAGE note 13.2) mod 2')

# (3), (4) centred, pair, variance and dilation forms against the direct committee sum
random.seed(20261012)
sets = [sorted(random.sample(range(1, 700, 4), N)) for N in [5] * 10 + [7] * 16 + [9] * 14 + [11] * 6]
tie = cancel = 0
for K in sets:
    s = sigma5(K)
    Y = [y(k) for k in K]
    yb = 0
    for v in Y:
        yb ^= v
    W = [v ^ yb for v in Y]
    P = {m: 0 for m in (1, 3, 5, 7, 10)}
    for w in W:
        for m in P:
            P[m] ^= pw(w, m)
    assert P[1] == 0 and P[10] == mul(P[5], P[5])
    assert s == mul(P[3], P[7]) ^ mul(P[5], P[5]), K
    pair = 0
    for wa, wb in combinations(W, 2):
        pair ^= mul(pw(mul(wa, wb), 3), pw(wa ^ wb, 4))
    assert pair == s
    q = {m: 0 for m in (1, 3, 5, 7)}
    for v in Y:
        for m in q:
            q[m] ^= pw(v, m)
    assert s == phi(q[1], q[3], q[5], q[7])
    Ye = {e: 0 for e in (1, 3, 5, 7)}
    for k in K:
        for e in Ye:
            Ye[e] ^= y(e * k)
    assert q[1] == Ye[1] and mul(q[3], 2) == Ye[1] ^ Ye[3] and mul(q[5], 4) == Ye[3] ^ Ye[5] and mul(q[7], 8) == Ye[1] ^ Ye[3] ^ Ye[5] ^ Ye[7]
    o3, o5, o7 = ordu(P[3]), ordu(P[5]), ordu(P[7])
    if 2 * o5 == o3 + o7:
        tie += 1
        assert ordu(s) > 2 * o5
print('(3) sigma5 = P3 P7 + P5^2 = sum_{a<b} (w_a w_b)^3 (w_a + w_b)^4 on %d sets (N = 5..11)' % len(sets))
print('(4) q_m are dilation sums: sigma5 = Phi(Y1, (Y1+Y3)/u, (Y3+Y5)/u^2, (Y1+Y3+Y5+Y7)/u^3) on the same sets')
print('(6) tie 2 ord P5 = ord P3 + ord P7 on %d of %d sets, always cancelling [%.0f s]' % (tie, len(sets), time.time() - T0))
assert tie >= len(sets) // 2

# (5) mod 4: the pair corrections drop out
for N0 in (1, 3):
    H4 = hankel_power_sums(8, 4, N0, E=(4, 5, 6, 7))
    Ph4 = phi_poly(8, 4)
    assert H4 == {k: (N0 * v) % 4 for k, v in pmul(Ph4, Ph4, 4).items() if (N0 * v) % 4}, N0
print('(5) det[p_{i+j}] = N Phi^2 mod 4 with p_{2m} = p_m^2 - 2 E_m (N = 1, 3 mod 4) [%.0f s]' % (time.time() - T0))
print('all claims pass.  The prize is not proved.')
