# Check: 8G = sum_{e,e'} e e' L_e(C) L_e'(tau C) R_{ee'}, with L_e = prod(e sqrt2 - y_i), R as in the text; and v(u_i - 1) = 3n/2 - 2.
import sys, random
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lucas_ladder as Ld
from lucas_ladder import *
n = Ld.n
ks = [k for k in range(1, 2*n, 4)]; klein = lambda k: min(k % n, (-k) % n)
rng = random.Random(3)
def samp(m):
    while True:
        kk = rng.sample(ks, m)
        if len({klein(k) for k in kk}) == m: return kk
for trial in range(4):
    kk = samp(7); n1 = 7
    y = [T(k) + T(-k) for k in kk]; w = [mul(I, T(k) - T(-k)) for k in kk]
    e = esym(y) + [ZERO]*4; f = esym(w) + [ZERO]*4
    Lp, Lm = pell_direct(y); Lpp, Lmp = pell_direct(w)
    def R(s, sp):   # s, sp = +-1
        A = mul(e[3] + s*mul(R2, e[2]), f[1] + sp*R2) + mul(f[3] + sp*mul(R2, f[2]), e[1] + s*R2) + 2*(n1-1)*mul(e[1] + s*R2, f[1] + sp*R2)
        return A
    tot = ZERO
    for s, Ls in ((1, Lp), (-1, Lm)):
        for sp, Lsp in ((1, Lpp), (-1, Lmp)):
            tot = tot + s*sp*mul(mul(Ls, Lsp), R(s, sp))
    g = G(kk)
    print(f"kk={kk}: 8G == four-term sum: {iszero(tot - 8*g)}; v(G)={val(g)}; v of the four terms: {[val(mul(mul(Ls, Lsp), R(s, sp))) for s, Ls in ((1, Lp), (-1, Lm)) for sp, Lsp in ((1, Lpp), (-1, Lmp))]}")
    # u_i - 1 = -2 sqrt2 / (y_i + sqrt2): valuation
    k = kk[0]; yi = T(k) + T(-k)
    num = -2*R2; den = yi + R2
    print(f"   v(-2 sqrt2) = {val(num)}, v(y_i + sqrt2) = {val(den)}, so v(u_i - 1) = {val(num) - val(den)} (3n/2 - 2 = {3*n//2 - 2})")
