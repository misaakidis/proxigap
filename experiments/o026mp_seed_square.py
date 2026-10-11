"""o026mp -- the seed step on the certificate side: at a double coincidence the mixed coefficient of the carry-free certificate is a
perfect square, delta^2 X^2 (framework section 183).

Model.  Over a field of characteristic 2 (here GF(2^31) = F_2[t]/(t^31 + t^3 + 1)) the quarter-turn constant is 1, so a quarter-turn pair becomes a
coincident pair and a seed (two quarter-turn pairs) becomes a double coincidence.  The carry-free certificate is F = D(q1 q2) (section 177 at
I = 1), with eta = x + 1/x, xbar = 1/x and D = sum_c xbar_c d/d eta_c.  Pull the pairs apart by nilpotents: points x_a, x_a + e1, x_b, x_b + e2
and three singles (e1^2 = e2^2 = 0), and let C be the e1 e2 coefficient of F (the mixed derivative at the double coincidence).

Claims.
  (1) [T] F vanishes at the double coincidence (the analogue of death) and its single openings (the e1 and e2 coefficients) are nonzero.
  (2) [T] C is a perfect square as a polynomial in the configuration: perturbing any one of the five configuration points by a third nilpotent
          e3, the e3 coefficient of C vanishes (a polynomial over a perfect field of characteristic 2 is a square iff all its formal partial
          derivatives vanish); checked on 12 random configurations x 5 points.  Control: the generic certificate is not a square (its partial
          derivatives are nonzero on 12 x 7 points).
  (3) [T] C vanishes when the two pairs coincide (x_a = x_b) and does not vanish when two singles coincide or when a single meets a pair point
          (20 random configurations each), so C = delta^2 X^2 with delta the pair chord and X a polynomial free of the singles' Vandermonde,
          unlike the committee-sum identity of section 175, where X = V_r + delta sum_c (y_a + y_c)(y_b + y_c).
  (4) [D] at a seed the certificate is a forced first-order tie (section 147) plus this mixed term, so its leading part is a square of known
          shape and its depth is 2 (ord delta + ord X) plus the two quarter-turn displacements: the seed step for the certificate reduces to a
          bound on ord X, the analogue of the case A / case B split of section 175.
Runtime: seconds.
"""
import random
import random, time
from collections import Counter
POLY, DEG = (1 << 31) | (1 << 3) | 1, 31            # GF(2^31) = F2[t]/(t^31 + t^3 + 1)
def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> DEG: a ^= POLY
    return r
def pw(a, e):
    r = 1
    while e:
        if e & 1: r = mul(r, a)
        a = mul(a, a); e >>= 1
    return r
def inv(a): return pw(a, (1 << DEG) - 2)
def cert(xs):                                      # D(q1 q2) with D = sum xbar d/d eta, eta = x + 1/x, xbar = 1/x  (I = 1 in a field of char 2)
    eta = [x ^ inv(x) for x in xs]; xb = [inv(x) for x in xs]; N = len(xs)
    e = [1] + [0] * N; f = [0] * (N + 1)
    for v, w in zip(eta, xb):
        for r in range(N, 0, -1):
            f[r] ^= mul(v, f[r - 1]) ^ mul(w, e[r - 1]); e[r] ^= mul(v, e[r - 1])
    q1 = mul(e[1], e[N - 1]) ^ e[N]; q2 = mul(e[3], e[N - 1]) ^ mul(e[2], e[N])
    Dq1 = mul(f[1], e[N - 1]) ^ mul(e[1], f[N - 1]) ^ f[N]
    Dq2 = mul(f[3], e[N - 1]) ^ mul(e[3], f[N - 1]) ^ mul(f[2], e[N]) ^ mul(e[2], f[N])
    return mul(q2, Dq1) ^ mul(q1, Dq2), mul(q2, Dq1), mul(q1, Dq2)

K = 3                                              # nilpotents e1, e2, e3 with e_i^2 = 0; element = dict over subsets (bitmask) -> GF(2^31)
def D_(a): return {0: a}
def dadd(p, q):
    r = dict(p)
    for k, v in q.items(): r[k] = r.get(k, 0) ^ v
    return r
def dmul(p, q):
    r = {}
    for a, x in p.items():
        if not x: continue
        for b, y in q.items():
            if y and not (a & b): r[a | b] = r.get(a | b, 0) ^ mul(x, y)
    return r
def dinv(p):
    a0 = p.get(0, 0); ia = inv(a0)
    nu = dmul({k: v for k, v in p.items() if k}, D_(ia))       # p = a0 (1 + nu)
    s, term = D_(1), D_(1)
    for _ in range(K):
        term = dmul(term, nu); s = dadd(s, term)               # char 2: (1 + nu)^-1 = 1 + nu + nu^2 + nu^3
    return dmul(s, D_(ia))
def cert_d(xs):
    eta = [dadd(x, dinv(x)) for x in xs]; xb = [dinv(x) for x in xs]; N = len(xs)
    e = [D_(1)] + [D_(0)] * N; f = [D_(0)] * (N + 1)
    for v, w in zip(eta, xb):
        for r in range(N, 0, -1):
            f[r] = dadd(dadd(f[r], dmul(v, f[r - 1])), dmul(w, e[r - 1])); e[r] = dadd(e[r], dmul(v, e[r - 1]))
    q1 = dadd(dmul(e[1], e[N - 1]), e[N]); q2 = dadd(dmul(e[3], e[N - 1]), dmul(e[2], e[N]))
    Dq1 = dadd(dadd(dmul(f[1], e[N - 1]), dmul(e[1], f[N - 1])), f[N])
    Dq2 = dadd(dadd(dadd(dmul(f[3], e[N - 1]), dmul(e[3], f[N - 1])), dmul(f[2], e[N])), dmul(e[2], f[N]))
    return dadd(dmul(q2, Dq1), dmul(q1, Dq2))

E1, E2, E3 = 1, 2, 4


def mixed(xa, xb, s, which=None):
    pts = [xa, xb] + list(s)
    d = [({0: p, E3: 1} if i == which else D_(p)) for i, p in enumerate(pts)]
    xs = [d[0], dadd(d[0], {E1: 1}), d[1], dadd(d[1], {E2: 1})] + d[2:]
    return cert_d(xs)


def run():
    rng = random.Random(3)
    R = lambda: rng.randrange(2, 1 << DEG)
    out = {}
    for _ in range(12):
        base = [R() for _ in range(5)]
        F = mixed(base[0], base[1], base[2:])
        assert F.get(0, 0) == 0 and F.get(E1, 0) != 0 and F.get(E2, 0) != 0
        for which in range(5):
            Fw = mixed(base[0], base[1], base[2:], which)
            assert Fw.get(E1 | E2, 0) != 0 and Fw.get(E1 | E2 | E3, 0) == 0
        gen = [R() for _ in range(7)]
        for which in range(7):
            xs = [{0: b, E3: 1} if i == which else D_(b) for i, b in enumerate(gen)]
            assert cert_d(xs).get(E3, 0) != 0
    out["square at the double coincidence, non-square generically"] = True
    for _ in range(20):
        xa, xb, s1, s2, s3 = (R() for _ in range(5))
        assert mixed(xa, xa, [s1, s2, s3]).get(E1 | E2, 0) == 0
        assert mixed(xa, xb, [s1, s1, s3]).get(E1 | E2, 0) != 0
        assert mixed(xa, xb, [xa, s2, s3]).get(E1 | E2, 0) != 0
    out["vanishes only when the pairs coincide"] = True
    return out


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(1)-(3) {run()}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
