#!/usr/bin/env python3
"""o026un_initial_form.py -- the initial-form theorem for Schur polynomials on torsion cosets and its two closed-form
corollaries (round note section 179; lane L draft DRAFT_torsion_cosets.md).  Self-contained: sympy only.

SETTING.  Error set T = {x_1..x_t} of the subgroup domain mu_N (characteristic zero, Z[zeta_N]); a torsion coset of G_m^t is
x_i = omega_i y^{v_i}; a weight w orders the coordinates into level sets B_1 > ... > B_r of sizes b_q, S_q = b_1 + ... + b_q.
The certificate variety of a monomial pencil (x^{k+c1}, x^{k+c2}) at margin 2 is {D_{j,j'} = 0}, D_{j,j'} := s_lambda = e_j e_{j'} -
e_{j-1} e_{j'+1} (two-column shape, conjugate (j', j)), (j, j') = (t+1-c2, t-c1).

CLAIMS (each an assert):
 T1  Theorem 1 (initial forms factor over the levels): for every partition lambda in the 2 x t box and every two-level split
     B_1 = {1..b_1} | B_2 = rest, the part of s_lambda(x_{B_1}/eps, x_{B_2}) of top eps^{-1}-degree equals
     s_{(lambda_1..lambda_{b_1})}(x_{B_1}) * s_{(lambda_{b_1+1}..lambda_t)}(x_{B_2});  t = 4, 5, 6, all b_1, all shapes
     (13 + 20 + 28 shapes); and the three-level form at t = 5 for all compositions (b_1, b_2, b_3).                    [P]
 C1b antipodal coset {x_{2i} = -x_{2i-1}} (free x_1, x_2, x_3; t = 6) lies in {D_{j,j'} = 0} iff j + j' is odd, all 1<=j<=j'<=5.  [P]
 C1c mu_M-coset unions: for M = 4 (two free cosets c*mu_4, c'*mu_4, t = 8) and M = 8 (one coset, t = 8),
     D_{j,j'} vanishes identically iff (j, j') mod M not in {(0,0), (1, M-1)}, all 1 <= j <= j' <= 7.                  [P]
 K   the coefficient of x^alpha in D_{j,j'} is the ballot number C(n1, j-n2) - C(n1, j-1-n2) (n2 twos, n1 ones), t = 5, 6. [P]
Runtime: about 1-2 minutes on one core.  The prize is not proved.
"""
import itertools, math, time
import sympy as sp

t0 = time.time()

def e(k, vars_):
    vars_ = list(vars_)
    if k < 0 or k > len(vars_): return sp.Integer(0)
    if k == 0: return sp.Integer(1)
    return sp.Add(*[sp.Mul(*c) for c in itertools.combinations(vars_, k)])

def schur(lam, vars_):
    """dual Jacobi-Trudi  s_lambda = det(e_{lambda'_i - i + j})."""
    lam = [l for l in lam if l > 0]
    if not lam: return sp.Integer(1)
    conj = [sum(1 for l in lam if l > c) for c in range(lam[0])]
    m = len(conj)
    M = sp.Matrix(m, m, lambda i, j: e(conj[i] - i + j, vars_))
    return sp.expand(M.det())

def D(j, jp, v): return sp.expand(e(j, v) * e(jp, v) - e(j - 1, v) * e(jp + 1, v))

def shapes_2box(t):
    return [lam for lam in itertools.product(range(3), repeat=t)
            if all(lam[i] >= lam[i + 1] for i in range(t - 1)) and sum(lam) > 0]

def top_part(expr, eps):
    """the terms of most negative eps-power (= top w-degree) of a Laurent polynomial in eps."""
    P = sp.Poly(sp.expand(expr * eps ** 40), eps)
    dmin = min(m[0] for m in P.monoms())
    return sp.expand(P.coeff_monomial(eps ** dmin))

# ------------------------------------------------------------------ T1, two levels
eps = sp.Symbol('eps')
n_checked = 0
for t in (4, 5, 6):
    X = sp.symbols(f'x1:{t + 1}')
    for lam in shapes_2box(t):
        for b1 in range(1, t):
            vars_ = [X[i] / eps for i in range(b1)] + list(X[b1:])
            lhs = top_part(schur(lam, vars_), eps)
            rhs = sp.expand(schur(lam[:b1], X[:b1]) * schur(lam[b1:], X[b1:]))
            assert sp.expand(lhs - rhs) == 0, ("T1 two-level", t, lam, b1)
            n_checked += 1
print(f"T1 PASS  two-level initial form = product of row-block Schur polynomials: {n_checked} (shape, split) pairs, t = 4, 5, 6  [{time.time()-t0:.0f}s]")

# ------------------------------------------------------------------ T1, three levels at t = 5 (weights 2, 1, 0 in eps^{-1})
t = 5; X = sp.symbols('x1:6'); n3 = 0
for lam in shapes_2box(t):
    for b1 in range(1, t - 1):
        for b2 in range(1, t - b1):
            vars_ = [X[i] / eps ** 2 for i in range(b1)] + [X[i] / eps for i in range(b1, b1 + b2)] + list(X[b1 + b2:])
            lhs = top_part(schur(lam, vars_), eps)
            rhs = sp.expand(schur(lam[:b1], X[:b1]) * schur(lam[b1:b1 + b2], X[b1:b1 + b2]) * schur(lam[b1 + b2:], X[b1 + b2:]))
            assert sp.expand(lhs - rhs) == 0, ("T1 three-level", lam, b1, b2)
            n3 += 1
print(f"T1 PASS  three-level form at t = 5: {n3} (shape, composition) pairs  [{time.time()-t0:.0f}s]")

# ------------------------------------------------------------------ C1b antipodal
a1, a2, a3 = sp.symbols('a1 a2 a3')
T = [a1, -a1, a2, -a2, a3, -a3]
res = {}
for j in range(1, 6):
    for jp in range(j, 6):
        res[(j, jp)] = (D(j, jp, T) == 0)
        assert res[(j, jp)] == ((j + jp) % 2 == 1), ("C1b", j, jp)
print("C1b PASS  antipodal coset in {D_{j,j'} = 0} iff j + j' odd:", sorted(k for k, v in res.items() if v), f"[{time.time()-t0:.0f}s]")

# ------------------------------------------------------------------ C1c coset unions
I = sp.I
c, cp = sp.symbols('c cp')
T4 = [c * I ** r for r in range(4)] + [cp * I ** r for r in range(4)]            # two mu_4-cosets, t = 8
zeta8 = sp.exp(2 * sp.pi * I / 8)
T8 = [c * zeta8 ** r for r in range(8)]                                          # one mu_8-coset, t = 8
for M, TT in ((4, T4), (8, T8)):
    for j in range(1, 8):
        for jp in range(j, 8):
            val = sp.simplify(sp.expand(D(j, jp, TT)))
            vanish = (val == 0)
            predicted = ((j % M, jp % M) not in {(0, 0), (1, M - 1)})
            assert vanish == predicted, ("C1c", M, j, jp, val)
print(f"C1c PASS  mu_M-coset unions in {{D_{{j,j'}} = 0}} iff (j, j') mod M not in {{(0,0), (1, M-1)}}: M = 4 (two cosets), 8 (one coset), t = 8  [{time.time()-t0:.0f}s]")

# ------------------------------------------------------------------ K ballot coefficients
cb = lambda a, b: math.comb(a, b) if 0 <= b <= a else 0
nk = 0
for t in (5, 6):
    X = sp.symbols(f'x1:{t + 1}')
    for j in range(1, t):
        for jp in range(j, t):
            P = sp.Poly(D(j, jp, X), *X)
            coeffs = dict(zip(P.monoms(), P.coeffs()))
            for alpha in itertools.product((0, 1, 2), repeat=t):
                if sum(alpha) != j + jp: continue
                n2 = alpha.count(2); n1 = alpha.count(1)
                assert int(coeffs.get(alpha, 0)) == cb(n1, j - n2) - cb(n1, j - 1 - n2), ("K", t, j, jp, alpha)
                nk += 1
print(f"K PASS  ballot coefficients of D_{{j,j'}}: {nk} monomials, t = 5, 6  [{time.time()-t0:.0f}s]")
print("ALL PASS (characteristic zero, symbolic; the prize is not proved)")
