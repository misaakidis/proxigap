import numpy as np, sympy as sp, itertools, sys
Gc = np.load('phi7_coeffs.npy'); supp = np.argwhere(Gc != 0); A = supp - 4; coef = Gc[tuple(supp.T)]
x = sp.symbols('s1:8')
def face(l):
    v = A @ np.asarray(l); mx = v.max(); idx = np.flatnonzero(v == mx); return A[idx], coef[idx], int(mx)
def poly_of(Al, cl):
    base = Al.min(axis=0); P = 0
    for a_, c_ in zip(Al, cl):
        P += sp.Integer(int(c_.imag)) * sp.prod([x[i] ** int(a_[i] - base[i]) for i in range(7)])
    return sp.expand(P), base
dirs = []
for a, b in ((1, 0), (2, 1), (1, 2), (1, -1), (-1, 1), (0, 1), (-1, -2), (-2, -1), (-1, 0), (0, -1)):
    dirs.append(((a,) * 4 + (b,) * 3, f"(a,a,a,a,b,b,b) a={a} b={b}"))
for a, b, c in ((2, 1, 3), (3, 1, 2), (2, 1, 0), (2, -1, 3), (2, -1, 1), (2, -1, -3), (-1, -2, 0), (1, -1, 0), (2, 1, -3), (-2, -3, -1)):
    dirs.append(((a,) * 3 + (b,) * 3 + (c,), f"(a,a,a,b,b,b,c) a={a} b={b} c={c}"))
for l, name in dirs:
    Al, cl, mx = face(l); P, base = poly_of(Al, cl)
    F = sp.factor_list(P)
    facs = [(sp.factor(f), e) for f, e in F[1]]
    short = [(str(f) if len(str(f)) < 90 else f"<{len(sp.Poly(f, *x).terms())} terms, deg {sp.Poly(f, *x).total_degree()}>", e) for f, e in facs]
    print(f"{name}: max {mx}, {len(Al)} monomials, content {F[0]}, factors: {short}")
