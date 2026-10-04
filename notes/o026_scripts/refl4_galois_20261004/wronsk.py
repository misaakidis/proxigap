import sys, itertools
sys.path.insert(0, '/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002')
from psi import ring, esym
n = 64; mul, add, mono, scal, tau, val = ring(n); ONE = [1] + [0] * (n - 1); ZERO = [0] * n
def esyms(ys): return esym(ys, mul, add, n)
def Qfull(ys):
    n1 = len(ys); m = (n1 - 1) // 2; e = esyms(ys); a = ZERO; b = ZERO
    for j in range(m + 1):
        a = add(a, scal(e[2 * j], 2 ** (m - j))); b = add(b, scal(e[2 * j + 1], -(2 ** (m - j))))
    return add(mul(e[1], a), b), add(mul(e[3], a), mul(e[2], b)), e
def primed(ys_other, m):
    e = esyms(ys_other); A = ZERO; B = ZERO
    for j in range(m + 1): A = add(A, scal(e[2 * j], 2 ** (m - j)))
    for j in range(m): B = add(B, scal(e[2 * j + 1], 2 ** (m - 1 - j)))
    return A, B, e
def check(ks, label):
    ys = [add(mono(k), mono(-k)) for k in ks]; n1 = len(ks); m = (n1 - 1) // 2
    Q1, Q2, e = Qfull(ys); print(f"{label}: ks={ks}  v(Q1)={val(Q1)} v(Q2)={val(Q2)}")
    for idx in range(n1):
        y = ys[idx]; others = ys[:idx] + ys[idx + 1:]; A, B, ep = primed(others, m)
        y2 = mul(y, y)
        Q1p = add(add(mul(B, y2), mul(mul(ep[1], B), y)), add(mul(ep[1], A), scal(B, -2)))
        alpha = add(mul(ep[2], B), mul(ep[1], A), -1); beta = mul(add(ep[3], scal(ep[1], -2)), B); gamma = add(mul(ep[3], A), scal(mul(ep[2], B), -2))
        Q2p = add(add(mul(alpha, y2), mul(beta, y)), gamma)
        okQ = (Q1p == Q1) and (Q2p == Q2)
        DQ1 = add(scal(mul(B, y2), 2), mul(mul(ep[1], B), y)); DQ2 = add(scal(mul(alpha, y2), 2), mul(beta, y))
        W = add(mul(Q1, DQ2), mul(Q2, DQ1), -1)
        s21 = add(mul(ep[1], ep[2]), ep[3], -1)
        Delta = add(mul(add(s21, scal(ep[1], 2)), B), mul(mul(ep[1], ep[1]), A), -1)
        quad = add(add(mul(B, y2), scal(mul(A, y), 2)), scal(B, 2))
        Wpred = mul(mul(y, Delta), quad)
        print(f"   point {ks[idx]:4d}: Q1,Q2 formulas {okQ}; Wronskian = y*Delta'*quad: {W == Wpred};  v(A')={val(A)} v(B')={val(B)} v(Delta')={val(Delta)} v(quad)={val(quad)} v(y)={val(y)}  v(2 D r) = {64 + val(Wpred) - 2 * val(Q1)}")
check([1, 17, 33, 49, 5, 37, 9], "failing fold, even lift")
check([1, 17, 33, -15, 5, 37, 9], "failing fold, odd lift (49 flipped)")
check([61, 53, 13, -39, -31, 5, -27], "generic configuration")
check([-23, -15, -31, -3, 21], "five pairs, horizon 32 data at 64")
