# The second-order term G_2 = sum_{c,c'} M_{cc'} delta_c delta'_{c'} with M_{cc'} = p_c q'_{c'} + p'_{c'} q_c + 12 q_c q'_{c'},
# q_c = d Q1(y)/d(second point of couple c) at D_0, p_c = d Q2(y)/..., primes = the w-side.  Decomposed by couple pair and by the four
# monomials y_c w_c', y_c y_c', w_c w_c', w_c y_c' of delta_c delta'_c' = (y_c + eps_c w_c)(w_c' - eps_c' y_c').
import sys
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from psi import ring, esym
n = 64; mul, add, mono, scal, tau, val = ring(n); ZERO = [0] * n; ONE = [1] + [0] * (n - 1)
def yz(k): return add(mono(k), mono(-k)), add(mono(k + 32), mono(32 - k), -1)
def Qs(xs):
    e = esym(xs, mul, add, n); m = 3; a = ZERO; b = ZERO
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    return add(mul(e[1], a), b), add(mul(e[3], a), mul(e[2], b))
def deriv(xs, idx):      # derivative of Q1, Q2 w.r.t. xs[idx] at xs: Q is quadratic in each point: Q(x) = A x^2 + B x + C -> Q' = 2A x + B; get A, B by 3 evaluations
    x0 = xs[idx]
    def at(x): 
        ys = list(xs); ys[idx] = x; return Qs(ys)
    Qp, Qm, Q0 = at(add(x0, ONE)), at(add(x0, ONE, -1)), at(x0)
    out = []
    for i in range(2):
        A2 = add(add(Qp[i], Qm[i]), scal(Q0[i], -2))            # 2A
        B = scal(add(Qp[i], Qm[i], -1), 1)                        # 2A x0 + ... : Qp - Qm = 2(2A x0 + B)/... careful: Qp - Qm = 4A x0 + 2B
        # Q'(x0) = 2A x0 + B = (Qp - Qm)/2
        d = [c // 2 for c in add(Qp[i], Qm[i], -1)]; assert all(c % 2 == 0 for c in add(Qp[i], Qm[i], -1))
        out.append(d)
    return out
couples = [1, 17, 5]; lone = 9
Y = {}; W = {}
for k in couples + [lone]: Y[k], W[k] = yz(k)
# D_0 on both sides: [y_c, -y_c] for the three couples then the lone
ys0 = []; ws0 = []
for k in couples: ys0 += [Y[k], scal(Y[k], -1)]; ws0 += [W[k], scal(W[k], -1)]
ys0.append(Y[lone]); ws0.append(W[lone])
q = {}; p = {}; qp = {}; pp = {}
for ci, k in enumerate(couples):
    d = deriv(ys0, 2 * ci + 1); q[k], p[k] = d
    d2 = deriv(ws0, 2 * ci + 1); qp[k], pp[k] = d2
print("first derivatives at D_0 (v): ", {k: (val(q[k]), val(p[k]), val(qp[k]), val(pp[k])) for k in couples})
# check the closed form q_c = (2 - y_c'^2)(2 - y_c''^2)(y_c^2 - y_L^2)
for k in couples:
    others = [kk for kk in couples if kk != k]; pred = ONE
    for kk in others: pred = mul(pred, add(scal(ONE, 2), mul(Y[kk], Y[kk]), -1))
    pred = mul(pred, add(mul(Y[k], Y[k]), mul(Y[lone], Y[lone]), -1))
    print(f"   q_{k} = (2-y'^2)(2-y''^2)(y_c^2 - y_L^2):", add(q[k], pred, -1) == ZERO)
def G2(eps):
    tot = ZERO; parts = {}
    for i, c in enumerate(couples):
        for j, cc in enumerate(couples):
            M = add(add(mul(p[c], qp[cc]), mul(pp[cc], q[c])), scal(mul(q[c], qp[cc]), 12))
            dc = add(Y[c], W[c], eps[i]); dcc = add(W[cc], Y[cc], -eps[j])
            term = mul(M, mul(dc, dcc)); parts[(c, cc)] = term; tot = add(tot, term)
    return tot, parts
for eps, lab in (((1, 1, 1), "even"), ((1, -1, 1), "odd")):
    tot, parts = G2(eps)
    print(f"{lab}: v(G_2) = {val(tot)};  by couple pair (c,c'):", {k: val(v) for k, v in parts.items()})
    sq = add(add(parts[(1, 17)], parts[(17, 1)]), add(parts[(1, 1)], parts[(17, 17)]))
    print(f"      square block (A,C pairs) v = {val(sq)};  v(A-C cross terms) = {val(add(parts[(1,17)], parts[(17,1)]))};  rest v = {val(add(tot, sq, -1))}")
