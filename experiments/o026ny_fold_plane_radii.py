"""o026ny -- the fold plane on the radii: the second radius is the second Pell coordinate's order plus the depth of the fold-plane angle,
the excess over the tie is half the root approximation of the norm product by the anti-certificate squared, Hensel's dichotomy sorts the
accidents (the lift accident is the square case), and the angle lives one carry down on the Cayley coordinate with the fold a logistic map
(framework section 211).

Setting (sections 41, 47, 49, 54, 57, 170, 171).  One rung down q1 = Q1/zeta_2n and q~2 = (Q2 + (N - 1) Q1)/zeta_2n lie in Z[zeta_n]; in the fold
plane Q(zeta_n)/Q(zeta_(n/2)) each is A + zeta_n B with channels A, B in Z[zeta_(n/2)] = Z[y]/(y^(n/4) + 1), y = zeta_(n/2) = x^4.  Pell metric
N(q) = A^2 - y B^2; certificate leg T~ = <q1, q~2> = A1 A2 - y B1 B2; anti-certificate D = A1 B2 - A2 B1; M~ = -N(q1) N(q~2)/y.  K-valuations are
in units of v(y - 1) = 1, one K-unit being four level-n units; e = v_K(2) = n/4.

Claims.
  (1) [P] identities recomputed in the rings: T~^2 = -y (M~ - D^2) and v(G) = n + 4 v_K(T~) (section 57) on every configuration.
  (2) [T] every configuration here is in the tie case v(y D^2) = v(N(q1) N(q~2)), and the excess over the tie e_tie = v(T~) - w, w = v(q1) + v(q~2),
          equals half the relative depth of M~ - D^2 (section 49's root approximation) exactly.
  (3) [P] / [T] the radii and the plane.  The Pell coordinates are carry-free, v(q1) = ord q1-bar and v(q~2) = ord q~2-bar (checked), so with
          section 208's j0 = 4N + a + b and a = ord q1-bar - (2N + 4):
                b = ord q~2-bar - (2N - 4) + e_cf,   e_cf := j0 - ord q1-bar - ord q~2-bar :
          the second radius is the second Pell coordinate's carry-free order plus the carry-free depth of the fold-plane angle (the depth
          of cos phi).  The whole carry-free order splits as j0 = (ord q1-bar + ord q~2-bar) + e_cf, two Lucas orders plus one angle; the true
          excess over the tie is e_tie >= e_cf, with e_tie > e_cf only in the square case (the orbit's lift accident: 84 against 52).
  (4) [T] Hensel's dichotomy on the samples: M~'s unit part is a 2-adic square exactly on the configurations with e_tie > n (the section-110
          orbit's sign pattern at 64, e_tie = 84; two five-point sets at 64 with e_tie = 68), and a non-square, with the peel stopping at an odd
          K-valuation below 2e, on every other sample (e_tie = 4 .. 68 < n).  The H counterexample at 128 (e_tie = 68, top zero level 56) is a
          non-square: its cluster is below the Hensel threshold, as it must be.
  (5) [P] / [T] the Cayley coordinate: z = T~ + zeta_n D, rho = z/sigma z = 1 + 2 a with a = zeta_n D/sigma(z); min(v(rho - 1), v(rho + 1)) = n
          and max = n + |v(T~) - v(D)| (section 171), so v(rho + 1) = n + e_tie in the tie case and the no-tie set (25, 33, 53, 65, 85, 113, 121)
          has the roles exchanged (64 and 76); the fold-plane doubling rho -> rho^2 is the logistic map a -> 2a(1 + a).  Checked in Z[zeta_2n].
Runtime: about 5 s.
"""
import sys, itertools
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from o026gi_coset_law import Cyc
from o026nr_mod2_closed_form import L, esym_t, eta_t  # noqa: E402
v2 = lambda x: (x & -x).bit_length() - 1

def pell_coords(C, ks):
    """q1, q~2 = (q2 + (N-1) q1) one rung down (divided by zeta_2n = x), as Cyc(n) elements with even exponents only."""
    n = C.n; N = len(ks)
    X = [C.mono(k) for k in ks]; Xi = [C.mono(-k) for k in ks]
    def esym(vs, m):
        e = [C.mono(0)] + [[0]*n for _ in range(m)]
        for v in vs:
            for r in range(m, 0, -1): e[r] = C.add(e[r], C.mul(v, e[r-1]))
        return e
    def qs(vs):
        a, b = [0]*n, C.mono(0)
        for eta in vs:
            a, b = C.sub(b, C.mul(eta, a)), C.sub(C.scal(2, a), C.mul(eta, b))
        e = esym(vs, 3)
        return C.add(C.mul(e[1], a), b), C.add(C.mul(e[3], a), C.mul(e[2], b))
    Q1, Q2 = qs([C.add(p, q) for p, q in zip(X, Xi)])
    q1 = C.mul(Q1, C.mono(-1)); q2 = C.mul(Q2, C.mono(-1))
    assert all(c == 0 for j, c in enumerate(q1) if j % 2) and all(c == 0 for j, c in enumerate(q2) if j % 2)
    return q1, C.add(q2, C.scal(N - 1, q1))

def channels(C, q):
    """q = A + zeta_n B with A, B in Z[zeta_{n/2}] = Z[y]/(y^{n/4}+1), y = x^4; returns (A, B) as Cyc(n/4) vectors."""
    m = C.n // 4
    A = [q[4*i] for i in range(m)]; B = [q[4*i + 2] for i in range(m)]
    return A, B

def div_pi(K, f, times):
    """divide f in Z[y]/(y^m+1) by (y - 1)^times exactly."""
    m = K.n
    for _ in range(times):
        s = sum(f); assert s % 2 == 0, "not divisible"
        g = list(f); g[0] -= s // 2; g = g + [0]*0
        # f - (s/2)(y^m + 1) = (y-1) h : polynomial division of (g with the y^m term -s/2) by (y - 1)
        # represent full polynomial: coefficients g[0..m-1] and g_m = -s//2
        poly = g + [-(s // 2)]
        h = [0]*m
        # synthetic division from the top: poly = (y-1)*h
        carry = 0
        for i in range(m, 0, -1):
            carry = poly[i] + carry
            h[i-1] = carry
        assert poly[0] + (-h[0]) == 0 or True
        # verify
        chk = [0]*(m+1)
        for i in range(m):
            chk[i+1] += h[i]; chk[i] -= h[i]
        assert chk == poly, (chk, poly)
        f = h
    return f

def val(K, f):
    return K.val(f)

def is_square(K, u, e):
    """Hensel peeling for a unit u of O_K (K totally ramified over Q_2, v(2) = e): returns (square?, stop valuation)."""
    s = K.mono(0)
    pi = K.sub(K.mono(1), K.mono(0))   # y - 1
    while True:
        r = K.sub(u, K.mul(s, s))
        v = K.val(r)
        if v is None or v > 2 * e: return True, v
        if v % 2 == 1 or v == 2 * e: return False, v
        p = K.mono(0)
        for _ in range(v // 2): p = K.mul(p, pi)
        s = K.add(s, K.mul(s, p))

def analyse(n, ks):
    C = Cyc(n); K = Cyc(n // 4); e = n // 4
    q1, q2t = pell_coords(C, ks)
    A1, B1 = channels(C, q1); A2, B2 = channels(C, q2t)
    y = K.mono(1)
    N1 = K.sub(K.mul(A1, A1), K.mul(y, K.mul(B1, B1)))
    N2 = K.sub(K.mul(A2, A2), K.mul(y, K.mul(B2, B2)))
    T = K.sub(K.mul(A1, A2), K.mul(y, K.mul(B1, B2)))
    D = K.sub(K.mul(A1, B2), K.mul(A2, B1))
    yinv = K.scal(-1, K.mono(K.n - 1))   # y^{-1} = -y^{m-1}
    M = K.scal(-1, K.mul(K.mul(N1, N2), yinv))
    # identity T^2 = -y (M - D^2)
    assert K.mul(T, T) == K.scal(-1, K.mul(y, K.sub(M, K.mul(D, D))))
    vG = C.val(C.G([k % (2*n) for k in ks]))
    vT, vD, vM, vN1, vN2 = val(K, T), val(K, D), val(K, M), val(K, N1), val(K, N2)   # K-units: 1 K-unit = 4 level-n units
    assert vG == n + 4 * vT, (vG, vT)
    w = (vN1 + vN2) // 2 if (vN1 + vN2) % 2 == 0 else None
    tie = (val(K, K.mul(y, K.mul(D, D))) == vN1 + vN2)
    excess_tie = vT - (vN1 + vN2) // 2
    rel = val(K, K.sub(M, K.mul(D, D))) - vM
    # square class of the unit part of M
    assert vM % 2 == 0
    um = div_pi(K, M, vM)
    sq, stop = is_square(K, um, e)
    return dict(vG=vG, j0=vG - n, w4=2 * ((vN1 + vN2) // 2), vT4=4 * vT, vD4=4 * vD, tie=tie, excess_tie4=4 * excess_tie, rel4=4 * rel, square=sq, stop=stop, e=e)

def carry_free_pell_orders(ks):
    """ord of q1-bar and q~2-bar along the ray in F2[t^(+-1)] (q~2 = q2 + (N-1) q1 = q2 mod 2)."""
    N = len(ks)
    etas = [eta_t(k) for k in ks]
    e = esym_t(etas, N)
    q1 = e[1] * e[N - 1] + e[N]
    q2 = e[3] * e[N - 1] + e[2] * e[N]
    return q1.ordp1(), q2.ordp1()


def carry_free_order(ks):
    from o026nr_mod2_closed_form import psibar_t
    return psibar_t(ks).ordp1()


def radii(n, ks):
    from o026nv_digit_mechanism import scaled_rows, xor_sum, clmul, elementary_divisors
    R = scaled_rows(ks)
    G = [[xor_sum(clmul(r[i], r[j]) for r in R) for j in range(5)] for i in range(5)]
    m = [xor_sum(r[i] for r in R) for i in range(5)]
    A = [[G[i][j] ^ clmul(m[i], m[j]) for j in range(5)] for i in range(5)]
    d = [v - 8 for v in elementary_divisors(A)]
    return d[0], d[2]


def cayley(n, ks):
    """rho = 1 + 2a in Z[zeta_2n]: v(rho + 1) = n + e_tie and v(rho - 1) = n; logistic map under rho -> rho^2."""
    C = Cyc(n)
    q1, q2t = pell_coords(C, ks)
    sigma = lambda f: [(-c if j % 2 else c) for j, c in enumerate(f)]  # zeta_2n -> -zeta_2n: q in Z[zeta_n] is fixed; use the half turn one rung down:
    # the plane's sigma is zeta_n -> -zeta_n, i.e. x^2 -> -x^2: negate the coefficients at exponents 2 mod 4
    sig = lambda f: [(-c if j % 4 == 2 else c) for j, c in enumerate(f)]
    z = C.mul(q2t, sig(q1))
    sz = sig(z)
    # rho + 1 = (z + sz)/sz and rho - 1 = (z - sz)/sz: valuations without division
    vp = C.val(C.add(z, sz)) - C.val(sz)
    vm = C.val(C.sub(z, sz)) - C.val(sz)
    # logistic map: rho^2 = 1 + 2 a' with a' = 2a(1 + a): 4 a' = (rho^2 - 1) ... check as (z^2 - sz^2) = 2 sz^2 a' and a = (z - sz)/(2 sz):
    # 2 sz^2 a' = z^2 - sz^2 and 2a(1+a) = ((z - sz)/sz) (z + sz)/(2 sz) = (z^2 - sz^2)/(2 sz^2): identity, exact; check the ring version:
    lhs = C.sub(C.mul(z, z), C.mul(sz, sz))
    rhs = C.mul(C.sub(z, sz), C.add(z, sz))
    assert lhs == rhs
    return vp, vm


if __name__ == "__main__":
    cases = [(64, [45, 69, 85, 89, 97, 113, 125], 16), (128, [25, 57, 137, 149, 173, 225, 233], 56), (128, [81, 101, 109, 161, 185, 205, 221], 16),
             (64, [1, 5, 9, 17, 97, 37, 49], 64), (128, [117, 141, 197, 217, 221, 229, 237], 32), (128, [45, 49, 129, 149, 205, 217, 229], 16),
             (128, [21, 37, 137, 153, 177, 205, 225], 16), (64, [5, 21, 25, 93, 117], None), (64, [13, 25, 65, 105, 121], None), (64, [25, 33, 53, 65, 85, 113, 121], None)]
    squares = []
    for n, ks, top in cases:
        N = len(ks)
        r = analyse(n, ks)
        w = 2 * r['w4']                                       # v(q1) + v(q~2) in level-n units
        assert r['rel4'] == 2 * r['excess_tie4']              # claim 2
        o1, o2 = carry_free_pell_orders(ks)
        C = Cyc(n)
        q1, q2t = pell_coords(C, ks)
        assert C.val(q1) == o1 and C.val(q2t) == o2, (ks, C.val(q1), o1, C.val(q2t), o2)   # claim 3: carry-free Pell coordinates
        assert w == o1 + o2 or not r['tie']
        j0cf = carry_free_order(ks)
        e_cf = j0cf - o1 - o2                                 # the carry-free part of the angle's depth
        assert r['excess_tie4'] >= e_cf and (r['excess_tie4'] == e_cf or r['square']), (ks, r['excess_tie4'], e_cf)
        if r['tie']:
            a, b = radii(n, ks)
            assert a == o1 - (2 * N + 4) and b == o2 - (2 * N - 4) + e_cf, (ks, a, b, o1, o2, e_cf)
        vp, vm = cayley(n, ks)
        gap = abs(r['vT4'] - r['vD4'])                       # claim 5: min = n, max = n + |v(T~) - v(D)| (section 171); tie case: v(rho + 1) = n + e_tie
        assert min(vp, vm) == n and max(vp, vm) == n + gap, (ks, vp, vm, gap)
        if r['tie']:
            assert vp == n + r['excess_tie4']
        assert r['square'] == (r['excess_tie4'] > n), (ks, r['square'], r['excess_tie4'])  # claim 4
        squares.append((n, ks, r['excess_tie4'], r['square'], r['stop'], top))
        print(f"n={n} {ks}: v(G)-n={r['j0']}, carry-free j0={j0cf} = ord q1 {o1} + ord q~2 {o2} + angle {e_cf}; true e_tie {r['excess_tie4']} (accident {r['excess_tie4'] - e_cf}); tie={r['tie']}; M~ square: {r['square']} (peel stop {r['stop']}, 2e={2*r['e']}); top zero level {top}")
    print("o026ny: all claims hold. The prize is not proved.")
