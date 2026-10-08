"""o026gc -- the Pfaffian (Cauchy-Gram) form of the core certificate, for every odd N.

Claim [P] (symbolic; this harness is the proof's computational part).
  For odd N and points x_1..x_N, let y = x + 1/x, w = i(x - 1/x), c = x^2 + x^-2, and let G be the
  Pell-ladder certificate  G = Q2(Y) Q1(W) + Q1(Y) Q2(W) + 2(N-1) Q1(Y) Q1(W)  (as in the discussion note, §23 ff.).
  With K_ab = (x_a - x_b)/(x_a + x_b), kappa_a = prod_{c != a} K_ac and the Cauchy-Gram form
      W(f, g) = sum_{a != b} f(x_a) K_ab g(x_b) / (kappa_a kappa_b),
  one has, for every odd N,
      G = i^(N+1) * prod_j c(x_j) * Pf_4(W)    (Pf_4 in the basis (c, 1/c, y, w)).

Proof structure.
  (1) Residue reduction (exact, all N).  With rho(t) = prod (t - x_j)/(t + x_j), 1/kappa_a = Res_{t=x_a} 1/(2 t rho(t)),
      and two applications of the residue theorem (the pole at t = -u contributes f(-u) rho(u), which has no residue
      at the points):
        W(f,g) = sum_{p in {0, oo, poles of g}} Res_{u=p} [ g(u) R_f(u) / (2 u rho(u)) ],
        R_f(u) = (Res_{t=0} + Res_{t=oo}) f(t)(t-u)/((t+u) 2 t rho(t)),
      using 1/rho = exp(2 sum_{m odd} P_m/(m t^m)) at oo and -exp(2 sum_{m odd} P_{-m} t^m / m) at 0 (N odd), and
      rho(h) at the holes h^4 = -1 (only when g = 1/c).  This harness evaluates these residues symbolically.
  (2) Generators.  P_{+-1}, P_{+-3} (power sums), X = prod x, H_h = prod (h - x_j) for the four holes, with
      rho(h) = -H_h/H_{-h},  prod c = prod_h H_h / X^2,  P_Y(+-sqrt2) and P_W(+-sqrt2) as hole-product pairs.
      The Pell side's even power sums P_{+-2} and N cancel.
  (3) The difference G - i^(N+1) prod(c) Pf_4(W) expands to 0 as a polynomial identity, for N = 1 and 3 mod 4.
  Also checked numerically: the residue reduction against the direct double sum (N = 5, 7), and the constant
  against the direct formulas (N = 5..13), and the bordered form G = -2 i^N prod(c) Pf(M)/prod K (N = 5, 7, 9).

Why two symbolic cases cover every odd N: both sides are polynomials in one fixed finite set of free symbols
(P_{+-1}, P_{+-3}, X, the four H_h); the even power sums and N cancel, and N enters only through i^N and (-1)^N.
A polynomial identity in free symbols survives every specialisation, so N = 1 and 3 mod 4 cover all odd N.

Consequence (with the linear algebra of §27.3): the bordered-Pfaffian form of §23.2 and the five-point reduction
H(X) = sum_S H(S) prod rho_S^-1 hold for every odd N.  The constant is derived, not matched:
moving the border column 1 next to K is two adjacent swaps (sign +1); Pf(M) = Pf(K~) Pf(B'^T K~^-1 B') (Schur complement);
Pf(K~) = prod K (Schur, the point 0 last, K(x,0) = 1); K~^-1 = DKD on the points (checked below; a uniform sign would
cancel in a 4x4 Pfaffian anyway); and the basis change (c, 1/x, x, 1/c) -> (c, 1/c, y, w) has determinant 2i.  Hence
G = i^(N+1) prod(c) * 2i * Pf(M)/prod K = -2 i^N prod(c) Pf(M)/prod K.

Runtime: about 20 seconds (sympy). Requires sympy.
"""
import cmath
import functools
import itertools
import random

import sympy as sp

I = sp.I
t, u, w_ = sp.symbols("t u w_")
P = {m: sp.Symbol("P%d" % m) for m in (1, 3, 5, 7)}
Q = {m: sp.Symbol("Pm%d" % m) for m in (1, 3, 5, 7)}
ORD = 8
FUN = {"c": lambda z: z**2 + z**-2, "y": lambda z: z + 1 / z, "w": lambda z: I * (z - 1 / z), "ic": lambda z: z**2 / (z**4 + 1)}
ZETA = (1 + I) / sp.sqrt(2)
HOLES = [ZETA, -ZETA, sp.conjugate(ZETA), -sp.conjugate(ZETA)]
RH = {i: sp.Symbol("r%d" % i) for i in range(4)}


def inv_rho_inf(var):
    s = sum(2 * P[m] * w_**m / m for m in P)
    return sp.series(sp.exp(s), w_, 0, ORD).removeO().subs(w_, 1 / var)


def inv_rho_0(var):
    s = sum(2 * Q[m] * w_**m / m for m in Q)
    return -sp.series(sp.exp(s), w_, 0, ORD).removeO().subs(w_, var)


def coeff_at0(expr, var, k):
    return sp.expand(sp.series(expr, var, 0, k + 2).removeO()).coeff(var, k)


def coeff_atinf(expr, var, k):
    z = sp.Symbol("z_")
    return sp.expand(sp.series(expr.subs(var, 1 / z), z, 0, -k + 2).removeO()).coeff(z, -k)


def R(f):
    F = FUN[f](t) * (t - u) / ((t + u) * 2 * t)
    return sp.simplify(coeff_at0(F * inv_rho_0(t), t, -1) - coeff_atinf(F * inv_rho_inf(t), t, -1))


def W(f, g):
    Rf = R(f)
    G = FUN[g](u) * Rf / (2 * u)
    tot = coeff_at0(G * inv_rho_0(u), u, -1) - coeff_atinf(G * inv_rho_inf(u), u, -1)
    if g == "ic":
        for i, h in enumerate(HOLES):
            tot += Rf.subs(u, h) / (8 * h**2 * RH[i])
    return sp.expand(tot)


PAIRS = [("c", "ic"), ("c", "y"), ("c", "w"), ("y", "ic"), ("w", "ic"), ("y", "w")]


def numeric_residue_check():
    rng = random.Random(1)
    worst = 0.0
    Wsym = {fg: W(*fg) for fg in PAIRS}
    for N in (5, 7):
        xs = [complex(rng.uniform(0.5, 1.5), rng.uniform(-1, 1)) for _ in range(N)]
        K = lambda a, b: (xs[a] - xs[b]) / (xs[a] + xs[b])
        kap = [functools.reduce(lambda p, c: p * K(a, c), [c for c in range(N) if c != a], 1) for a in range(N)]
        rho = lambda z: functools.reduce(lambda p, x: p * (z - x) / (z + x), xs, 1)
        num = {**{P[m]: sum(x**m for x in xs) for m in P}, **{Q[m]: sum(x**-m for x in xs) for m in Q}}
        for i, h in enumerate(HOLES):
            num[RH[i]] = rho(complex(h))
        fn = {"c": lambda z: z**2 + z**-2, "y": lambda z: z + 1 / z, "w": lambda z: 1j * (z - 1 / z), "ic": lambda z: z**2 / (z**4 + 1)}
        for f, g in PAIRS:
            direct = sum(fn[f](xs[a]) * K(a, b) * fn[g](xs[b]) / (kap[a] * kap[b]) for a in range(N) for b in range(N) if a != b)
            val = complex(Wsym[(f, g)].subs(num).evalf())
            worst = max(worst, abs(val - direct) / abs(direct))
    assert worst < 1e-8, worst
    return Wsym, worst


def symbolic_identity(Wsym):
    P1, P3, Pm1, Pm3 = P[1], P[3], Q[1], Q[3]
    P2, Pm2, N, X = sp.symbols("P2 Pm2 N X")
    Hz, Hmz, Hzb, Hmzb = sp.symbols("Hz Hmz Hzb Hmzb")
    sub_r = {RH[0]: -Hz / Hmz, RH[1]: -Hmz / Hz, RH[2]: -Hzb / Hmzb, RH[3]: -Hmzb / Hzb}
    Wc = {k: sp.expand(v.subs(sub_r)) for k, v in Wsym.items()}
    Pf = Wc[("c", "ic")] * Wc[("y", "w")] + Wc[("c", "y")] * Wc[("w", "ic")] - Wc[("c", "w")] * Wc[("y", "ic")]
    gram = sp.expand(Hz * Hmz * Hzb * Hmzb / X**2 * Pf)

    def esym(p1, p2, p3):
        return p1, (p1**2 - p2) / 2, (p1**3 - 3 * p1 * p2 + 2 * p3) / 6

    def qvec(p, Pp, Pm):
        e1, e2, e3 = esym(*p)
        b = (Pp + Pm) / 2
        a = (Pp - Pm) / (2 * sp.sqrt(2))
        return e1 * a + b, e3 * a + e2 * b

    results = {}
    for Nmod in (1, 3):
        eps = (-I) ** Nmod
        pY = (P1 + Pm1, P2 + Pm2 + 2 * N, P3 + Pm3 + 3 * (P1 + Pm1))
        pW = (I * (P1 - Pm1), -(P2 + Pm2 - 2 * N), -I * (P3 - Pm3 - 3 * P1 + 3 * Pm1))
        q1y, q2y = qvec(pY, -Hz * Hzb / X, -Hmz * Hmzb / X)
        q1w, q2w = qvec(pW, eps * Hzb * Hmz / X, eps * Hz * Hmzb / X)
        pell = q2y * q1w + q1y * q2w + 2 * (N - 1) * q1y * q1w
        d = sp.expand(pell - I ** (Nmod + 1) * gram)
        d = sp.expand(sp.radsimp(sp.expand(d)))
        results[Nmod] = d
    return results


def numeric_constant_check():
    prod = lambda it: functools.reduce(lambda a, b: a * b, it, 1)

    def esym(v):
        e = [1]
        for y in v:
            e = [e[0]] + [e[k] + e[k - 1] * y for k in range(1, len(e))] + [e[-1] * y]
        return e

    def Qs(v):
        a, b = 0, 1
        for eta in v:
            a, b = b - eta * a, 2 * a - eta * b
        e = esym(v) + [0] * 4
        return e[1] * a + b, e[3] * a + e[2] * b

    rng = random.Random(9)
    out = {}
    for N in (5, 7, 9, 11, 13):
        xs = [cmath.exp(1j * rng.uniform(0, 6.28)) * rng.uniform(0.8, 1.2) for _ in range(N)]
        ys = [x + 1 / x for x in xs]
        ws = [1j * (x - 1 / x) for x in xs]
        q1, q2 = Qs(ys)
        q1w, q2w = Qs(ws)
        Gv = q2 * q1w + q2w * q1 + q1 * q1w * 2 * (N - 1)
        K = lambda a, b: (xs[a] - xs[b]) / (xs[a] + xs[b])
        kap = [prod(K(a, c) for c in range(N) if c != a) for a in range(N)]
        fn = {"c": lambda z: z**2 + z**-2, "ic": lambda z: z**2 / (z**4 + 1), "y": lambda z: z + 1 / z, "w": lambda z: 1j * (z - 1 / z)}
        Wd = lambda f, g: sum(fn[f](xs[a]) * K(a, b) * fn[g](xs[b]) / (kap[a] * kap[b]) for a in range(N) for b in range(N) if a != b)
        pf = Wd("c", "ic") * Wd("y", "w") - Wd("c", "y") * Wd("ic", "w") + Wd("c", "w") * Wd("ic", "y")
        ratio = Gv / ((1j) ** (N + 1) * prod(fn["c"](x) for x in xs) * pf)
        assert abs(ratio - 1) < 1e-9, (N, ratio)
        out[N] = ratio
    return out


def bordered_checks():
    """(i) inverse of the bordered Schur matrix: (K~^{-1})_{ab} = K_ab/(kappa_a kappa_b) on the points;
    (ii) bordered normalisation G = -2 i^N prod(c) Pf(M) / prod K, M = [[K, B], [-B^T, 0]], B = (c, 1/x, 1, x, 1/c)."""
    import numpy as np

    def pf(A):
        n = len(A)
        if n == 0:
            return 1
        tot = 0
        for j in range(1, n):
            if A[0][j] == 0:
                continue
            idx = [k for k in range(n) if k not in (0, j)]
            tot += (-1) ** (j + 1) * A[0][j] * pf([[A[r][c] for c in idx] for r in idx])
        return tot

    prod = lambda it: functools.reduce(lambda a, b: a * b, it, 1)
    rng = random.Random(4)
    worst_inv = worst_bord = 0.0
    for N in (5, 7, 9):
        xs = [cmath.exp(1j * rng.uniform(0, 6.28)) * rng.uniform(0.8, 1.2) for _ in range(N)]
        K = [[(xs[a] - xs[b]) / (xs[a] + xs[b]) if a != b else 0 for b in range(N)] for a in range(N)]
        Kt = np.zeros((N + 1, N + 1), dtype=complex)
        Kt[:N, :N] = K
        Kt[:N, N] = 1
        Kt[N, :N] = -1
        Ri = np.linalg.inv(Kt)[:N, :N]
        kap = [prod(K[a][c] for c in range(N) if c != a) for a in range(N)]
        for a in range(N):
            for b in range(N):
                if a != b:
                    worst_inv = max(worst_inv, abs(Ri[a, b] / (K[a][b] / (kap[a] * kap[b])) - 1))
        ys = [x + 1 / x for x in xs]
        ws = [1j * (x - 1 / x) for x in xs]

        def Qs(v):
            a_, b_ = 0, 1
            for eta in v:
                a_, b_ = b_ - eta * a_, 2 * a_ - eta * b_
            e = [1]
            for y in v:
                e = [e[0]] + [e[k] + e[k - 1] * y for k in range(1, len(e))] + [e[-1] * y]
            e = e + [0] * 4
            return e[1] * a_ + b_, e[3] * a_ + e[2] * b_

        q1, q2 = Qs(ys)
        q1w, q2w = Qs(ws)
        Gv = q2 * q1w + q2w * q1 + q1 * q1w * 2 * (N - 1)
        c = lambda x: x**2 + x**-2
        Bc = [c, lambda x: 1 / x, lambda x: 1, lambda x: x, lambda x: 1 / c(x)]
        n = N + 5
        M = [[0] * n for _ in range(n)]
        for a in range(N):
            for b in range(N):
                M[a][b] = K[a][b]
            for j in range(5):
                M[a][N + j] = Bc[j](xs[a])
                M[N + j][a] = -Bc[j](xs[a])
        pK = prod(K[a][b] for a, b in itertools.combinations(range(N), 2))
        rhs = -2 * (1j) ** N * prod(c(x) for x in xs) * pf(M) / pK
        worst_bord = max(worst_bord, abs(Gv / rhs - 1))
    assert worst_inv < 1e-8 and worst_bord < 1e-8, (worst_inv, worst_bord)
    return worst_inv, worst_bord


if __name__ == "__main__":
    Wsym, worst = numeric_residue_check()
    print("residue reduction vs direct double sum: max rel err %.1e" % worst)
    print("W(y,w) =", sp.factor(sp.nsimplify(Wsym[("y", "w")])))
    print("W(c,y) =", sp.factor(sp.nsimplify(Wsym[("c", "y")])), "  (= -i s21(W))")
    print("W(c,w) =", sp.factor(sp.nsimplify(Wsym[("c", "w")])), "  (= -i s21(Y))")
    res = symbolic_identity(Wsym)
    for Nmod, d in res.items():
        print("N = %d mod 4: G - i^(N+1) prod(c) Pf_4(W) =" % Nmod, d)
        assert d == 0
    consts = numeric_constant_check()
    print("constant check G / (i^(N+1) prod c Pf_4 W) at N = 5..13:", {k: round(abs(v), 12) for k, v in consts.items()})
    wi, wb = bordered_checks()
    print("bordered checks: K~^-1 = DKD (max dev %.1e); G = -2 i^N prod c Pf(M)/prod K (max dev %.1e)" % (wi, wb))
    print("o026gc: Pfaffian form G = i^(N+1) prod(c) Pf_4(W) holds for every odd N. PASS")
