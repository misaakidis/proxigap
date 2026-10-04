# Valuations of the pieces of 8G/(L_- L'_-) = 8D + delta(2sqrt2 C + 4D) + delta'(2sqrt2 B + 4D) + delta delta' R_{++},  D = 2 Lambda_sigma.
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lucas_ladder as Ld
from lucas_ladder import *
n = Ld.n
def inv_unit_times(num, den):   # num/den where den = pi^v * unit: return (num * conj-product) / N(den) as ring element if exact, else None
    return divide(num, den)
for kk in ([1,5,9,13,17,21,25], [1,5,9,13,17], [5,9,13,49,21]):
    n1 = len(kk)
    y = [T(k) + T(-k) for k in kk]; w = [mul(I, T(k) - T(-k)) for k in kk]
    e = esym(y) + [ZERO]*4; f = esym(w) + [ZERO]*4
    Lp, Lm = pell_direct(y); Lpp, Lmp = pell_direct(w)
    D = e[2] + f[2] + 2*(n1-1)*ONE                      # = 2 Lambda_sigma
    B = mul(e[2], f[1]) + f[3] + 2*(n1-1)*f[1]
    C = e[3] + mul(e[1], f[2]) + 2*(n1-1)*e[1]
    A = mul(e[3], f[1]) + mul(e[1], f[3]) + 2*(n1-1)*mul(e[1], f[1])
    Rpp = A + mul(R2, B) + mul(R2, C) + 2*D
    g = G(kk)
    # delta = L+/L- - 1 = (L+ - L-)/L- ; work with numerators over the common denominator L- L'-:
    # 8G = (L- L'-) [8D + (L+ - L-)/L- (2sqrt2 C + 4D) + (L'+ - L'-)/L'- (2sqrt2 B + 4D) + (L+-L-)(L'+-L'-)/(L- L'-) R++]
    # multiply through by L- L'-:  8G = 8D L- L'- + (L+-L-) L'- (2sqrt2 C + 4D) + (L'+-L'-) L- (2sqrt2 B + 4D) + (L+-L-)(L'+-L'-) R++
    t1 = 8*mul(D, mul(Lm, Lmp)); t2 = mul(mul(Lp - Lm, Lmp), 2*mul(R2, C) + 4*D); t3 = mul(mul(Lpp - Lmp, Lm), 2*mul(R2, B) + 4*D); t4 = mul(mul(Lp - Lm, Lpp - Lmp), Rpp)
    assert iszero(t1 + t2 + t3 + t4 - 8*g)
    print(f"kk={kk}: v(G)={val(g)} (G''=G/2: {val(g)-n}); v(8G)={val(8*g)}; v(L-)={val(Lm)}, v(L+ - L-)={val(Lp-Lm)}, v(L'+ - L'-)={val(Lpp-Lmp)}")
    print(f"   v(Lambda_sigma)={val(D)-n}, v(B)={val(B)}, v(C)={val(C)}, v(A)={val(A)}, v(R++)={val(Rpp)}, v(2sqrt2 C + 4D)={val(2*mul(R2,C)+4*D)}, v(2sqrt2 B + 4D)={val(2*mul(R2,B)+4*D)}")
    print(f"   four terms of 8G: v(8D L L') = {val(t1)}, v(delta-term) = {val(t2)}, v(delta'-term) = {val(t3)}, v(delta delta' R++) = {val(t4)}  -> sum has v = {val(8*g)}")
    # pairwise partial sums to see which cancel
    print(f"   v(t1+t2)={val(t1+t2)}, v(t1+t3)={val(t1+t3)}, v(t2+t3)={val(t2+t3)}, v(t1+t2+t3)={val(t1+t2+t3)}, v(t2+t3+t4)={val(t2+t3+t4)}")
