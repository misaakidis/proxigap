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
  (7) [P] Three atoms enclose almost no area.  For three points w1, w2, w3 with s = w1 + w2 + w3:
          sum_{i<j} (w_i w_j)^3 (w_i + w_j)^4 = s * ((w1 w2 w3)^3 + s^3 e2(w^3)); it vanishes for centred atoms (s = 0).
  (8) [P] / [T] Shoelace recursion on the 2-adic tree.  With v_a = (w_a^3, w_a^7), sigma5 = sum_{a<b} det(v_a, v_b) (char 2), so
          Area(node) = Area(left) + Area(right) + det(V_left, V_right), V = subtree sum.  [T] On the sample the minimal node order is
          attained once or twice; when twice, the two nodes are the top split and the first odd|odd split inside the even child
          (three atoms, claim 7) and they cancel.
  (9) [P] Interference digits.  In det[p_{i+j}]_{r x r} with p_{2m} = p_m^2 - 2E_m, every term of E-degree e has coefficient divisible
          by 2^e, and the largest E-degree is C(r, 2): the glued Hankel is exact modulo 2^(C(r,2)+1) (one binary digit per pair).
          Checked for r = 2, 3, 4 here; r = 5 (E-degree 10, exact mod 2^11) by a scratch sympy run.
  (10) [T] Rigid noise.  With eta_k = x^k + x^-k at x = 1 + pi and E_m = (p_m^2 - p_{2m})/2, ord_pi(E_m mod 2) = 4m on every set when
          C(N, 2) is odd (the leading coefficient is C(N, 2) mod 2); for C(N, 2) even (N = 5, 9) the order depends on the set.
  (11) [P] Tropical FRI.  For an integer polynomial f and R >= 4, f(zeta_R) = A + zeta_R B with A = f_even(zeta_{R/2}),
          B = f_odd(zeta_{R/2}); with a = v(A), b = v(B) at level R/2:  v(f(zeta_R)) = 2 min(a, b) if a != b, and 2a + 1 if a = b.
          Proof: valuations double up one level; f = (A + B) + pi B with zeta_R = 1 + pi; on a tie the residue field F2 forces
          v(A + B) >= 2a + 2 while v(pi B) = 2a + 1.  Folding to the bottom: v(f(zeta_R)) is a binary tournament on the R/2 integers
          l_r = v2(C_r - C_{r+R/2}) (C_r the coefficient sum over exponents = r mod R; the antipodal differences, i.e. diameters),
          climbing the exponent bits low bit first.  Checked against v2 of the norm (Bareiss determinant of multiplication by f in
          Z[x]/(x^{R/2} + 1)) for random integer polynomials at R = 4, 8, 16, 32.  Corollaries: G != 0 iff some diameter difference is
          nonzero; a tie at height h costs 2^(L-1-h) ticks (the half-turn lemma at h = 0); for n > lambda(J), v(G) = n + lambda (freeze).
  (12) [P] The committee sum and its raised minor are Prony residuals.  Fit three atoms to the centred configuration: f(T) = T^3 +
          (P5/P3) T + P3 is the cubic whose power sums reproduce P3 and P5 (Newton in char 2 with e1 = 0).  With rho_a = f(w_a), the residual
          of point a from the fitted atoms,
              sigma5 = P3 * sum_a w_a rho_a^2,        U5 := P3 P9 + P5 P7 + P3^4 = det[[P3, P5], [P7, P9 + P3^3]] = P3 * sum_a rho_a^3.
          Proof: rho is orthogonal to 1, w, w^2, w^3, w^5 (these are the fitted moments); expand w f(w)^2 and f(w)^3 and use p_{2m} = p_m^2.
          Both vanish on centred three-atom configurations (rho = 0 there).  R2 at N = 7 (o026qn claim 40) is ord U5 >= ord sigma5 + 1
          (u-order): a cube of residuals against a square of residuals times a position.  Asserted as P3 sigma5 = sum_a w g(w)^2 and
          P3^2 U5 = sum_a g(w)^3 with g = P3 f, on random sets N = 5..11, and U5 = 0 on random centred triples.
          [C] (scratch census, fold/jetR2 sfcensus): the S-fraction of rho(s) = sum r_i s^i, r = (P3, P5, P7, P9 + P3^3, ...), has u-integral
          coefficients g_i for centred Box points (all 11,440 class sets in range(16) at N = 7; 3,000 random N = 7, 800 N = 9, 300 N = 11),
          but not for linear digit models: a 2-adic Stieltjes property of Box points.  U5/sigma5 = g1 + g2 + g3, so it implies R2 at N = 7.
  (13) [P] / [T] The S-fraction is made of committee sums.  rho(S) = f_odd(z)/(z f_even(z)) = sum_{i>=1} r_i S^i, S = z^2,
          f(z) = prod_a (1 + w_a z) over the centred points.  Its Hankel determinants are committee sums of every odd size:
              H_k^(0)(rho) = det[r_{1+i+j}]_{k x k} = sigma_{2k+1} = sum_{|B| = 2k+1} Vand(w_B),
              H_k^(1)(rho) = det[r_{2+i+j}]_{k x k} = tau_{2k+1}  = sum_{|B| = 2k+1} Vand(w_B) e_{2k}(w_B),
          [P] for k = 1, 2 (claims 1-3 and o026qp claim 94); [T] for k <= 4 (H^(0)) and k <= 3 (H^(1)) at N = 9.  e_{2k}(w_B) measures how
          nearly the committee contains the centre of mass.  Hence the S-fraction coefficients are
              g_{2k-1} = tau_{2k+1} sigma_{2k-1} / (sigma_{2k+1} tau_{2k-1}),   g_{2k} = sigma_{2k+3} tau_{2k-1} / (sigma_{2k+1} tau_{2k+1}),
          and the 2-adic Stieltjes property of claim 12 [C] is a convexity statement about committee sums: growing committees by two
          costs strictly more depth each time ("thermodynamic stability" of the committee gas).
  (14) [T] Fold-time law for the R2 gap.  Under the fold k -> 2k - 1 of the configuration (every chord's Dickson part is squared,
          Box_{2a-1} + Box_{2b-1} = Box_{2m-1} D_{(a-b)/4}^2, leading coefficients stay 1), the R2 gap g = ord U5 - ord sigma5 (u) maps to
          2g when g >= 2 and stays exactly 1 when g = 1: on 250 random N = 7 sets over three folds the gap sequences are (2,4,8), (4,8,16),
          (3,6,12), (8,16,32), ... and (1,1,1) on the 12 tight sets.  So the slack never decreases forward in fold-time and the tight
          configurations are fixed points of the fold: the configuration-level analogue of the tropical FRI rule (double, or double minus
          one on a tie).  Asserted on 40 sets here.
  (15) [T] / [D] Induction on N along the tree: committee sums glue by a tropical convolution.  Split K at its top node into K0 |_| K1;
          every cross chord y_a + y_b (a in K0, b in K1) has the same order d (the node's chord) by the chord law, so
              sigma_m(K) = sum_j sum_{B0, B1} V(B0) V(B1) prod_cross(...),   ord sigma_m(K) ~ min_j [ord sigma_j(K0) + ord sigma_{m-j}(K1) + j(m-j) d].
          [T] On 196 N = 7 sets the tropical value is exact for m = 7 on all, for m = 5 on 192 (4 deeper), for m = 3 on 184 (12 deeper), and
          the actual order is never shallower.  [D] With j(m-j) = (m^2 - j^2 - (m-j)^2)/2 the right side is m^2 d/2 plus the infimal convolution
          of the two halves' profiles minus j^2 d/2, so strong convexity (second differences >= d) passes from the halves to K; the parent's chord
          is smaller, so the property climbs the tree.  The step-2 second differences are the Stieltjes ladder rungs (o026qn claim 43).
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
# (7) three atoms
random.seed(7)
for _ in range(300):
    w = [random.randrange(1, 1 << 18) for _ in range(3)]
    A = 0
    for i, j in combinations(range(3), 2):
        A ^= mul(pw(mul(w[i], w[j]), 3), pw(w[i] ^ w[j], 4))
    sv = w[0] ^ w[1] ^ w[2]
    c3 = [pw(v, 3) for v in w]
    e2 = mul(c3[0], c3[1]) ^ mul(c3[0], c3[2]) ^ mul(c3[1], c3[2])
    assert A == mul(sv, pw(mul(mul(w[0], w[1]), w[2]), 3) ^ mul(pw(sv, 3), e2))
print('(7) three-atom area = s((w1 w2 w3)^3 + s^3 e2(w^3)) on 300 triples')


# (8) shoelace recursion on the 2-adic tree
def tree_terms(K):
    Y = [y(k) for k in K]
    yb = 0
    for v in Y:
        yb ^= v
    W = dict(zip(K, [v ^ yb for v in Y]))
    out = []

    def V(S):
        p3 = p7 = 0
        for a in S:
            p3 ^= pw(W[a], 3)
            p7 ^= pw(W[a], 7)
        return p3, p7

    def rec(S, bit):
        if len(S) <= 1:
            return
        L = [a for a in S if not (a >> bit) & 1]
        R = [a for a in S if (a >> bit) & 1]
        if L and R:
            (l3, l7), (r3, r7) = V(L), V(R)
            out.append((mul(l3, r7) ^ mul(l7, r3), bit, len(L), len(R)))
        rec(L, bit + 1)
        rec(R, bit + 1)
    rec(sorted(K), 2)
    return out


random.seed(8)
twice = 0
for t in range(30):
    K = random.sample(range(1, 500, 4), random.choice([7, 9]))
    tt = tree_terms(K)
    tot = 0
    for term in tt:
        tot ^= term[0]
    assert tot == sigma5(K)
    m = min(ordu(term[0]) for term in tt)
    mins = [term for term in tt if ordu(term[0]) == m]
    assert len(mins) in (1, 2)
    if len(mins) == 2:
        twice += 1
        (_, b1, l1, r1), (_, b2, l2, r2) = sorted(mins, key=lambda q: q[1])
        assert b1 == 2 and (l1 + r1) % 2 == 1 and l2 % 2 == 1 and r2 % 2 == 1 and ordu(sigma5(K)) > m
print('(8) shoelace recursion exact on 30 sets; minimal node attained twice on %d (top split + odd|odd, cancelling) [%.0f s]'
      % (twice, time.time() - T0))


# (9) interference digits
def hankel_E(r):
    nodd = r - 1                      # odd moments p_1, p_3, ..., p_{2r-3}
    odd = list(range(1, 2 * r - 2, 2))
    halves = sorted({m // 2 for m in range(2, 2 * r - 1, 2)})
    nv = 1 + len(odd) + len(halves)    # N, odd moments, E's
    M = 1 << 40
    var = lambda i: pvar(i, nv)
    p = {0: var(0)}
    for i, m in enumerate(odd):
        p[m] = var(1 + i)
    Eidx = {h: 1 + len(odd) + i for i, h in enumerate(halves)}

    def get(m):
        if m not in p:
            h = m // 2
            g = get(h)
            p[m] = padd(pmul(g, g, M), {k: (-2 * v) % M for k, v in var(Eidx[h]).items()}, M)
        return p[m]
    H = pdet([[get(i + j) for j in range(r)] for i in range(r)], M)
    top = 0
    for mono, co in H.items():
        co = co if co < M // 2 else co - M
        e = sum(mono[1 + len(odd):])
        top = max(top, e)
        assert co % (1 << e) == 0
    return top


for r, want in ((2, 1), (3, 3), (4, 6)):
    assert hankel_E(r) == want
print('(9) interference of order e carries 2^e; max order C(r,2) = 1, 3, 6 for r = 2, 3, 4 [%.0f s]' % (time.time() - T0))

# (10) rigid noise
J10, MOD10 = 120, 8


def smul(a, b):
    r = [0] * J10
    for i, ai in enumerate(a):
        if ai:
            for j in range(J10 - i):
                if b[j]:
                    r[i + j] = (r[i + j] + ai * b[j]) % MOD10
    return r


def spow(a, k):
    r = [1] + [0] * (J10 - 1)
    while k:
        if k & 1:
            r = smul(r, a)
        a = smul(a, a)
        k >>= 1
    return r


one_pi = [1, 1] + [0] * (J10 - 2)
inv_pi = [(-1) ** i % MOD10 for i in range(J10)]
random.seed(10)
for N in (6, 7, 10, 11):
    for t in range(2):
        K = random.sample(range(1, 128, 4), N)
        et = [[(u + v) % MOD10 for u, v in zip(spow(one_pi, k), spow(inv_pi, k))] for k in K]
        P = {}
        for m in (1, 2, 3, 4, 6, 8):
            s_ = [0] * J10
            for e_ in et:
                s_ = [(u + v) % MOD10 for u, v in zip(s_, spow(e_, m))]
            P[m] = s_
        for m in (1, 2, 3, 4):
            Em = [((u - v) % MOD10) // 2 % 2 for u, v in zip(smul(P[m], P[m]), P[2 * m])]
            assert Em.index(1) == 4 * m, (N, m)
print('(10) ord E_m = 4m for C(N,2) odd (N = 6, 7, 10, 11) [%.0f s]' % (time.time() - T0))


# (11) tropical FRI
def v2i(n):
    if n == 0:
        return 10 ** 9
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def bareiss(A):
    A = [row[:] for row in A]
    n, sign, prev = len(A), 1, 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for i in range(k + 1, n):
                if A[i][k]:
                    A[k], A[i] = A[i], A[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[-1][-1]


def norm_v(c, R):
    h = R // 2
    red = [0] * h
    for i, ci in enumerate(c):
        q, r = divmod(i % R, h)
        red[r] += ci if q == 0 else -ci
    # multiplication matrix of f in Z[x]/(x^h + 1)
    Mx = [[0] * h for _ in range(h)]
    for j in range(h):
        for i, ci in enumerate(red):
            q, r = divmod(i + j, h)
            Mx[r][j] += ci if q == 0 else -ci
    return v2i(bareiss(Mx))


def tournament(c, R):
    C = [0] * R
    for i, ci in enumerate(c):
        C[i % R] += ci

    def val(cls, Rl):
        if Rl == 2:
            return v2i(cls[0] - cls[1])
        a, b = val(cls[0::2], Rl // 2), val(cls[1::2], Rl // 2)
        if a != b:
            return 2 * min(a, b) if min(a, b) < 10 ** 9 else 10 ** 9
        return 10 ** 9 if a == 10 ** 9 else 2 * a + 1
    return val(C, R)


random.seed(11)
cnt = 0
for R in (4, 8, 16, 32):
    for t in range(40):
        c = [random.choice([0, 0, 1, -1, 2, -2, 3, 4, 8, -8, 6, 12]) for _ in range(random.randrange(1, 3 * R))]
        assert norm_v(c, R) == tournament(c, R), (R, c)
        cnt += 1
print('(11) tropical FRI tournament = v2(norm) on %d integer polynomials, R = 4..32 [%.0f s]' % (cnt, time.time() - T0))
# (12) Prony residuals
random.seed(12)
for t in range(25):
    K = random.sample(range(1, 500, 4), random.choice([5, 7, 9, 11]))
    Y = [y(k) for k in K]
    yb = 0
    for v in Y:
        yb ^= v
    W = [v ^ yb for v in Y]
    P = {m: 0 for m in (3, 5, 7, 9)}
    for w in W:
        for m in P:
            P[m] ^= pw(w, m)
    s5 = mul(P[3], P[7]) ^ mul(P[5], P[5])
    U5 = mul(P[3], P[9]) ^ mul(P[5], P[7]) ^ pw(P[3], 4)
    A = B = 0
    for w in W:
        g = mul(P[3], pw(w, 3)) ^ mul(P[5], w) ^ mul(P[3], P[3])
        A ^= mul(w, pw(g, 2))
        B ^= pw(g, 3)
    assert A == mul(P[3], s5) and B == mul(mul(P[3], P[3]), U5)
for t in range(200):
    a, b = random.randrange(1, 1 << 16), random.randrange(1, 1 << 16)
    tri = [a, b, a ^ b]
    P = {m: 0 for m in (3, 5, 7, 9)}
    for w in tri:
        for m in P:
            P[m] ^= pw(w, m)
    assert mul(P[3], P[9]) ^ mul(P[5], P[7]) ^ pw(P[3], 4) == 0 and mul(P[3], P[7]) ^ mul(P[5], P[5]) == 0
print('(12) sigma5 = P3 sum w f(w)^2, U5 = P3 sum f(w)^3 (Prony residuals); both vanish on centred triples [%.0f s]' % (time.time() - T0))
# (13) Hankel dictionary
def esym_list(Wl, k):
    e = [1] + [0] * k
    for w in Wl:
        for j in range(k, 0, -1):
            e[j] ^= mul(e[j - 1], w)
    return e


def det2(M):
    if len(M) == 1:
        return M[0][0]
    r = 0
    for j in range(len(M)):
        if M[0][j]:
            r ^= mul(M[0][j], det2([row[:j] + row[j + 1:] for row in M[1:]]))
    return r


random.seed(13)
for t in range(3):
    K = random.sample(range(1, 300, 4), 9)
    Y = [y(k) for k in K]
    yb = 0
    for v in Y:
        yb ^= v
    W = [v ^ yb for v in Y]
    e = esym_list(W, 9)
    L = 8
    num = [e[2 * i + 1] if 2 * i + 1 <= 9 else 0 for i in range(L + 1)]
    den = [e[2 * i] if 2 * i <= 9 else 0 for i in range(L + 1)]
    r = [0] * (L + 1)
    for i in range(L + 1):
        acc = num[i]
        for j in range(1, i + 1):
            acc ^= mul(den[j], r[i - j])
        r[i] = acc
    for k in (1, 2, 3):
        m = 2 * k + 1
        sg = tu = 0
        for B in combinations(range(9), m):
            p = 1
            for i, j in combinations(B, 2):
                p = mul(p, W[i] ^ W[j])
            sg ^= p
            tu ^= mul(p, esym_list([W[i] for i in B], m)[m - 1])
        assert det2([[r[1 + i + j] for j in range(k)] for i in range(k)]) == sg
        assert det2([[r[2 + i + j] for j in range(k)] for i in range(k)]) == tu
print('(13) H_k(rho) = sigma_(2k+1), shifted H_k(rho) = sum V(B) e_2k(B), k = 1..3, N = 9 [%.0f s]' % (time.time() - T0))
# (14) fold-time law
def r2gap(K):
    Y = [y(k) for k in K]
    yb = 0
    for v in Y:
        yb ^= v
    W = [v ^ yb for v in Y]
    P = {m: 0 for m in (3, 5, 7, 9)}
    for w in W:
        for m in P:
            P[m] ^= pw(w, m)
    s5 = mul(P[3], P[7]) ^ mul(P[5], P[5])
    U5 = mul(P[3], P[9]) ^ mul(P[5], P[7]) ^ pw(P[3], 4)
    return ordu(U5) - ordu(s5)


random.seed(31)
for t in range(40):
    K = random.sample(range(1, 200, 4), 7)
    g0 = r2gap(K)
    g1 = r2gap([2 * k - 1 for k in K])
    assert g0 >= 1 and (g1 == 2 * g0 if g0 >= 2 else g1 == 1), (K, g0, g1)
print('(14) R2 gap under k -> 2k - 1: doubles, or stays 1 on tight sets (40 sets) [%.0f s]' % (time.time() - T0))
# (15) tropical convolution along the top split
def sig_profile(Yl, maxm):
    out = [1] + [0] * maxm
    for m in range(1, maxm + 1):
        acc = 0
        for B in combinations(range(len(Yl)), m):
            p = 1
            for i, j in combinations(B, 2):
                p = mul(p, Yl[i] ^ Yl[j])
            acc ^= p
        out[m] = acc
    return out


random.seed(17)
exact = total = 0
for t in range(60):
    K = random.sample(range(1, 400, 4), 7)
    K0 = [k for k in K if not (k >> 2) & 1]
    K1 = [k for k in K if (k >> 2) & 1]
    if not K0 or not K1:
        continue
    Y0 = [y(k) for k in K0]
    Y1 = [y(k) for k in K1]
    d = ordu(Y0[0] ^ Y1[0])
    S0, S1, S = sig_profile(Y0, len(K0)), sig_profile(Y1, len(K1)), sig_profile(Y0 + Y1, 7)
    for m in (3, 5, 7):
        terms = [ordu(S0[j]) + ordu(S1[m - j]) + j * (m - j) * d for j in range(m + 1)
                 if j <= len(K0) and m - j <= len(K1) and S0[j] and S1[m - j]]
        assert ordu(S[m]) >= min(terms)
        total += 1
        exact += ordu(S[m]) == min(terms)
assert exact >= 0.9 * total
print('(15) committee sums glue by a tropical convolution at the top split: never shallower, exact on %d of %d [%.0f s]' % (exact, total, time.time() - T0))
print('all claims pass.  The prize is not proved.')
