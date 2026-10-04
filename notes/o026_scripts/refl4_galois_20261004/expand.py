# Taylor expansion of the certificate G = Q2(y)Q1(w) + Q2(w)Q1(y) + 12 Q1(y)Q1(w)  (w = i z = tau y) around the degenerate shadow D_0
# (each couple {sigma, eps i sigma} -> {sigma, -sigma}) in a formal scale lambda on the displacements delta_c = y_c + eps_c w_c (cosine side),
# delta'_c = w_c - eps_c y_c (sine side).  Ring Z[t]/(t^64+1), t = zeta_128; lambda-polynomials = lists of ring elements, truncated at degree DEG.
import sys
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from psi import ring
n = 64; mul, add, mono, scal, tau, val = ring(n); ZERO = [0] * n; ONE = [1] + [0] * (n - 1)
DEG = 16
def P(c): return [c] + [ZERO] * DEG                                   # constant lambda-polynomial
def padd(f, g, s=1): return [add(a, b, s) for a, b in zip(f, g)]
def pmul(f, g):
    h = [ZERO] * (DEG + 1)
    for i, a in enumerate(f):
        if not any(a): continue
        for j, b in enumerate(g):
            if i + j > DEG: break
            if any(b): h[i + j] = add(h[i + j], mul(a, b))
    return h
def pscal(f, c): return [scal(a, c) for a in f]
def esym(xs):
    e = [P(ONE)]
    for x in xs:
        e = [e[0]] + [padd(e[k], pmul(e[k - 1], x)) for k in range(1, len(e))] + [pmul(e[-1], x)]
    return e
def Qs(xs):                       # xs: 7 lambda-polynomials (the y- or w-values); returns Q1, Q2 as lambda-polynomials
    e = esym(xs); m = 3; a = P(ZERO); b = P(ZERO)
    for j in range(m + 1):
        a = padd(a, pscal(e[2 * j], 2 ** (m - j))); b = padd(b, pscal(e[2 * j + 1], -(2 ** (m - j))))
    return padd(pmul(e[1], a), b), padd(pmul(e[3], a), pmul(e[2], b)), e
def yz(k):                        # y = t^k + t^-k, w = i z = i (t^k - t^-k) = t^(k+32) - t^(32-k)
    return add(mono(k), mono(-k)), add(mono(k + 32), mono(32 - k), -1)
def lam(c): return [ZERO, c] + [ZERO] * (DEG - 1)                    # lambda * c
def run(eps, label):
    couples = [(1, eps[0]), (17, eps[1]), (5, eps[2])]; lone = 9
    ys = []; ws = []
    for k, e in couples:
        y, w = yz(k); dy = add(y, w, e); dw = add(w, y, -e)             # delta = y + eps w ; delta' = w - eps y
        ys += [P(y), padd(P(scal(y, -1)), lam(dy))]; ws += [P(w), padd(P(scal(w, -1)), lam(dw))]
    y, w = yz(lone); ys.append(P(y)); ws.append(P(w))
    Q1y, Q2y, ey = Qs(ys); Q1w, Q2w, ew = Qs(ws)
    G = padd(padd(pmul(Q2y, Q1w), pmul(Q2w, Q1y)), pscal(pmul(Q1y, Q1w), 12))
    vG = [val(c) for c in G]; vQ1 = [val(c) for c in Q1y]; vQ2 = [val(c) for c in Q2y]
    total = ZERO
    for c in G: total = add(total, c)
    print(f"{label}: eps = {eps};  v(G at lambda=1) = {val(total)}  (= v(G'') + 64)")
    print("   order k :", list(range(DEG + 1)))
    print("   v(G_k)  :", vG)
    print("   v(Q1_k) :", vQ1)
    print("   v(Q2_k) :", vQ2)
    return G
Ge = run((1, 1, 1), "even lift [1,17,33,49,5,37,9]")
Go = run((1, -1, 1), "odd lift  [1,17,33,-15,5,37,9]")
Gb = run((1, 1, -1), "even lift, couple B flipped")
Gc = run((-1, -1, 1), "even lift, A and C flipped")
# order-by-order comparison between even and odd lifts (same Taylor coefficients at D_0, displacement of couple C differs in sign)
print("v(G_k(even) - G_k(odd)):", [val(add(a, b, -1)) for a, b in zip(Ge, Go)])
print("v(G_k(even) + G_k(odd)):", [val(add(a, b)) for a, b in zip(Ge, Go)])
