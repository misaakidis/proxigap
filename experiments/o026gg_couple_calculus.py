"""o026gg -- the couple calculus (discussion note, section 40).

Claims.  A couple is {a, ia}; r(x) = (c, 1/x, 1, x, 1/c), c = x^2 + x^-2; T_S the committee term of section 38.4.
  (1) [P] Bookkeeping.  For a couple swap S = S0 + {a} -> S' = S0 + {ia}:
        T_S'/T_S = -(det B_S'/det B_S) * prod_{u outside S, S'} K(a,u)/K(ia,u)
      (the K's between S0 and the couple cancel exactly; the twin weight K(a,ia) = -i gives the sign; the outsider ratios are
      1 + O(pi^(n + n/2 - nu_au - nu_ia,u)) with exponent >= n).  So a couple slot enters the family sum as the row r(a) - r(ia).
  (2) [P] Couple row law:  r(a) - r(ia) = (2c, (1+i)/a, 0, (1-i)a, 2/c) = (1-i) o_a + (1-i)^2 e_a,
      o_a = (0, i/a, 0, a, 0) (dipole modes, half-carry), e_a = i (c, 0, 0, 0, 1/c) (quadrupole modes, full carry), constant killed.
  (3) [P] Pigeonhole: reduced determinants with > 2 o-rows, > 2 e-rows, or no non-couple row in the constant column vanish;
      a family of five couple slots vanishes identically.
  (4) [P] Two couples decouple:
        det[r(a1)-r(ia1), r(a2)-r(ia2), r(x3), r(x4), r(x5)] = (1-i)^2 D_oo + (1-i)^3 D_oe + (1-i)^4 D_ee,
        D_oo = i (a2/a1 - a1/a2) V(c3,c4,c5)/(c3 c4 c5),   D_ee = (c4(a1) - c4(a2))/(c(a1) c(a2)) * V(x3,x4,x5)/(x3 x4 x5),
      with c4 = x^4 + x^-4 and V(t3,t4,t5) = (t4-t3)(t5-t3)(t5-t4).
  (5) [P] Whole couple: det[..., r(a), r(ia), ...] = -det[..., r(a), (1-i) o_a + (1-i)^2 e_a, ...].
  (6) [T] Exact in Z[zeta_128]: the (o,o) law v = n + 20 + 2 nu12 + 2 Sigma345 (rows scaled to rho = x^2(1+x^4) r) on two families.
Runtime: about 2 seconds.  Requires sympy and numpy.
"""
import cmath
import functools
import itertools
import random

import numpy as np
import sympy as sp

prod = lambda it: functools.reduce(lambda a, b: a * b, it, 1)
cfun = lambda t: t**2 + t**-2
rrow = lambda t: np.array([cfun(t), 1 / t, 1, t, 1 / cfun(t)])
orow = lambda a: np.array([0, 1j / a, 0, a, 0])
erow = lambda a: 1j * np.array([cfun(a), 0, 0, 0, 1 / cfun(a)])
E = 1 - 1j


def esym_num(v, m):
    e = [1] + [0] * m
    for y in v:
        for k in range(m, 0, -1):
            e[k] += y * e[k - 1]
    return e


def qs_num(v):
    a, b = 0, 1
    for eta in v:
        a, b = b - eta * a, 2 * a - eta * b
    e = esym_num(v, 3)
    return e[1] * a + b, e[3] * a + e[2] * b


def G_num(xs):
    N = len(xs)
    q1, q2 = qs_num([x + 1 / x for x in xs])
    p1, p2 = qs_num([1j * (x - 1 / x) for x in xs])
    return q2 * p1 + p2 * q1 + 2 * (N - 1) * q1 * p1


def claim1():
    rng = random.Random(11)
    N = 9
    xs = [cmath.exp(1j * rng.uniform(0, 6.28)) for _ in range(N - 1)]
    xs.append(1j * xs[0])
    K = lambda p, q: (p - q) / (p + q)

    def T(S):
        out = [t for t in range(N) if t not in S]
        return G_num([xs[s] for s in S]) * prod(cfun(xs[t]) for t in out) * prod((xs[s] + xs[t]) / (xs[s] - xs[t]) for s in S for t in out)

    detB = lambda S: np.linalg.det(np.array([rrow(xs[s]) for s in S]))
    S0 = [1, 2, 3, 4]
    S, Sp = [0] + S0, [N - 1] + S0
    outs = [u for u in range(N) if u not in S + Sp]
    ratio = (T(Sp) / T(S)) / (-(detB(Sp) / detB(S)) * prod(K(xs[0], xs[u]) / K(xs[N - 1], xs[u]) for u in outs))
    assert abs(ratio - 1) < 1e-9, ratio
    return abs(ratio - 1)


def claim2():
    a = sp.symbols("a")
    I = sp.I
    c = lambda t: t**2 + t**-2
    r = lambda t: sp.Matrix([c(t), 1 / t, 1, t, 1 / c(t)])
    o = sp.Matrix([0, I / a, 0, a, 0])
    e = I * sp.Matrix([c(a), 0, 0, 0, 1 / c(a)])
    d = sp.simplify(r(a) - r(I * a) - ((1 - I) * o + (1 - I) ** 2 * e))
    assert d == sp.zeros(5, 1)
    d2 = sp.simplify(r(a) - r(I * a) - sp.Matrix([2 * c(a), (1 + I) / a, 0, (1 - I) * a, 2 / c(a)]))
    assert d2 == sp.zeros(5, 1)
    return True


def claim3():
    rng = random.Random(3)
    pts = [cmath.exp(1j * rng.uniform(0, 6.28)) * rng.uniform(0.8, 1.2) for _ in range(5)]
    five = np.linalg.det(np.array([rrow(p) - rrow(1j * p) for p in pts]))
    three_o = np.linalg.det(np.array([orow(pts[0]), orow(pts[1]), orow(pts[2]), rrow(pts[3]), rrow(pts[4])]))
    three_e = np.linalg.det(np.array([erow(pts[0]), erow(pts[1]), erow(pts[2]), rrow(pts[3]), rrow(pts[4])]))
    scale = abs(np.linalg.det(np.array([rrow(p) for p in pts])))
    worst = max(abs(five), abs(three_o), abs(three_e)) / scale
    assert worst < 1e-12, worst
    return worst


def claim4_5():
    rng = random.Random(4)
    worst = 0.0
    for _ in range(3):
        a1, a2, x3, x4, x5 = [cmath.exp(1j * rng.uniform(0, 6.28)) * rng.uniform(0.8, 1.2) for _ in range(5)]
        R = [rrow(x3), rrow(x4), rrow(x5)]
        full = np.linalg.det(np.array([rrow(a1) - rrow(1j * a1), rrow(a2) - rrow(1j * a2)] + R))
        D = lambda p, q: np.linalg.det(np.array([p, q] + R))
        doo, dee = D(orow(a1), orow(a2)), D(erow(a1), erow(a2))
        doe = D(orow(a1), erow(a2)) + D(erow(a1), orow(a2))
        cs = [cfun(x3), cfun(x4), cfun(x5)]
        V = lambda t: (t[1] - t[0]) * (t[2] - t[0]) * (t[2] - t[1])
        doo_cl = 1j * (a2 / a1 - a1 / a2) * V(cs) / prod(cs)
        c4 = lambda t: t**4 + t**-4
        dee_cl = (c4(a1) - c4(a2)) / (cfun(a1) * cfun(a2)) * V([x3, x4, x5]) / (x3 * x4 * x5)
        worst = max(worst, abs(doo / doo_cl - 1), abs(dee / dee_cl - 1), abs((E**2 * doo + E**3 * doe + E**4 * dee) / full - 1))
        whole = np.linalg.det(np.array([rrow(a1), rrow(1j * a1)] + R))
        whole_cl = -np.linalg.det(np.array([rrow(a1), E * orow(a1) + E**2 * erow(a1)] + R))
        worst = max(worst, abs(whole / whole_cl - 1))
    assert worst < 1e-9, worst
    return worst


def claim6():
    n = 64
    B = [[sp.binomial(i, j) for j in range(n)] for i in range(n)]

    def mono(e):
        e %= 2 * n
        v = [0] * n
        if e < n:
            v[e] = 1
        else:
            v[e - n] = -1
        return v

    add = lambda a, b: [p + q for p, q in zip(a, b)]
    sub = lambda a, b: [p - q for p, q in zip(a, b)]

    def mul(a, b):
        r = [0] * (2 * n)
        for i, p in enumerate(a):
            if p:
                for j, q in enumerate(b):
                    if q:
                        r[i + j] += p * q
        return [r[i] - r[i + n] for i in range(n)]

    def val(a):
        best = None
        for j in range(n):
            cj = sum(a[i] * int(B[i][j]) for i in range(j, n))
            if cj:
                vv = n * ((cj & -cj).bit_length() - 1) + j
                best = vv if best is None else min(best, vv)
        return best

    def rho(k):
        T = add(mono(0), mono(4 * k))
        return [mul(T, T), mul(mono(k), T), mul(mono(2 * k), T), mul(mono(3 * k), T), mono(4 * k)]

    def det(M):
        if len(M) == 1:
            return M[0][0]
        tot = [0] * n
        for j in range(len(M)):
            t = mul(M[0][j], det([row[:j] + row[j + 1:] for row in M[1:]]))
            tot = add(tot, t) if j % 2 == 0 else sub(tot, t)
        return tot

    v2 = lambda m: (m & -m).bit_length() - 1
    nu = lambda a, b: 2 ** v2(a - b)
    out = []
    for ks in ([125, 5, 97, 109, 1], [25, 45, 73, 29, 85]):
        a1, a2, x3, x4, x5 = ks
        rows = [[add(p, q) for p, q in zip(rho(a), rho(a + n // 2))] for a in (a1, a2)] + [rho(k) for k in (x3, x4, x5)]
        v = val(det(rows))
        pred = n + 20 + 2 * nu(a1, a2) + 2 * sum(nu(p, q) for p, q in itertools.combinations((x3, x4, x5), 2))
        assert v == pred, (ks, v, pred)
        out.append((ks, v))
    return out


if __name__ == "__main__":
    print("(1) couple-swap bookkeeping, rel err %.1e" % claim1())
    print("(2) couple row law (sympy):", claim2())
    print("(3) pigeonhole vanishings, rel size %.1e" % claim3())
    print("(4)-(5) two-couple decoupling and whole-couple law, rel err %.1e" % claim4_5())
    for ks, v in claim6():
        print("(6) n = 64", ks, "v =", v, "= n + 20 + 2 nu12 + 2 Sigma345")
    print("all claims pass")
