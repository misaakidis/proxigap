# N_n = Res(G'', t^n + 1) = +-lead^n prod_alpha (alpha^n + 1) over the complex roots of G'';  (1/n) log|N_n| -> Mahler measure m(G'').
import sys, math, cmath
from shadow import build
from psi import ring
from normG import norm, factor
ks = eval(sys.argv[1])
Q1, Q2, G = build(ks)                                     # Z[i][t] with i a constant: for the norm we need i = t^{n/2}: use the ring version
# Mahler measure of G'' as a function of t with i = e^{i pi/2} fixed (the complex embedding where i = sqrt(-1)):
G2 = {e: (a / 2, b / 2) for e, (a, b) in G.items()}
def Gval(z):
    return sum(complex(a, b) * z**e for e, (a, b) in G2.items())
M = 1 << 14
m = sum(math.log(abs(Gval(cmath.exp(2j * math.pi * (k + 0.5) / M)))) for k in range(M)) / M
print(f"ks={ks}: Mahler measure m(G'') = {m:.5f}  (Jensen: average of log|G''| on the unit circle)")
for n in (32, 64, 128):
    R = ring(n); mul, add, mono, scal, tau, val = R
    from normG import G2_elem
    g = G2_elem(n, ks, R); N = norm(g, n, R)
    fac, rest = factor(N, 300000)
    odd = {p: e for p, e in fac.items() if p != 2}
    print(f"  rung n={n}: v_2(N)={fac.get(2,0)}  (1/n)log|N| = {math.log(abs(N))/n:.5f}   2-adic share (v_2 log2)/n = {fac.get(2,0)*math.log(2)/n:.5f}   odd accidents: {odd}  unfactored: {len(str(rest)) if rest > 1 else 0} digits")
