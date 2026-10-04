# The accident mass as a convergent series.  N_n = Res(G'', t^n + 1) = c^n prod_alpha (alpha^n + 1); with beta = the root or its reciprocal inside the disc,
#   log|N_n| = n m(G'') + sum_{roots of unity} log|1 + alpha^n| + sum_{|alpha| != 1} log|1 + beta^n|,   log(1 + x) = sum_k (-1)^(k-1) x^k / k.
# So  sum_p a_p log p = n m - w_0 log 2 + sum_k (-1)^(k-1) P_{nk}(beta) / k,  P_j = power sums of the inside roots.  Checked against exact factored norms.
import sys, math, cmath
import numpy as np
from shadow import build
from psi import ring
from normG import norm, factor, G2_elem
def roots_of(G):
    lo = min(G); hi = max(G)
    coeffs = [complex(*G.get(e, (0, 0))) for e in range(hi, lo - 1, -1)]   # highest first
    return np.roots(coeffs), complex(*G[hi]), lo
for ks in ([1,5,9,13,17], [1,5,9,45,49], [1,37,9,13,17], [1,5,9,13,17,21,25]):
    Q1, Q2, G = build(ks)
    G2 = {e: (a//2, b//2) for e, (a, b) in G.items()}   # G'' = G/2 as in mahler.py (integral: asserted in normG)
    al, c, lo = roots_of(G2)
    M = 1 << 14
    m = sum(math.log(abs(sum(complex(*G2[e]) * z**e for e in G2))) for z in (cmath.exp(2j*math.pi*(k+0.5)/M) for k in range(M))) / M
    onunit = [a for a in al if abs(abs(a) - 1) < 1e-6]; off = [a for a in al if abs(abs(a) - 1) >= 1e-6]
    inside = [a if abs(a) < 1 else 1/a for a in off]
    # root-of-unity test for unit-circle roots
    def ru(a):
        for d in range(1, 4*256):
            if abs(a**d - 1) < 1e-7: return d
        return None
    orders = sorted({ru(a) for a in onunit})
    print(f"ks={ks}: deg {len(al)}, |c|={abs(c):.0f}, m(G'')={m:.5f}; {len(onunit)} roots on the unit circle (orders {orders}), {len(off)} off; "
          f"|inside| range [{min(abs(b) for b in inside):.4f}, {max(abs(b) for b in inside):.4f}]")
    for n in (32, 64, 128):
        R = ring(n); N = norm(G2_elem(n, ks, R), n, R); fac, rest = factor(N, 300000)
        w0 = fac.get(2, 0); odd = {p: e for p, e in fac.items() if p != 2}
        acc = math.log(abs(N)) - w0*math.log(2)                       # exact accident mass sum_p a_p log p
        res_formula = n*math.log(abs(c)) + sum(math.log(abs(a**n + 1)) for a in al)
        cyc = sum(math.log(abs(a**n + 1)) for a in onunit)            # unit-circle roots: should be w0 log 2 exactly
        waves = sum(math.log(abs(1 + b**n)) for b in inside)          # each off-circle root (paired with its reciprocal) -> one wave term
        # geometric series of the waves: sum_k (-1)^(k-1) P_{nk}/k, P_j = sum_beta beta^j (real part)
        P = lambda j: sum(b**j for b in inside).real
        series = [sum((-1)**(k-1) * P(n*k)/k for k in range(1, K+1)) for K in (1, 2, 3, 6)]
        print(f"  n={n}: exact log|N| = {math.log(abs(N)):.6f}  resultant formula = {res_formula:.6f}  |  w0={w0}, accidents {odd}, unfactored digits {len(str(rest)) if rest>1 else 0}")
        print(f"        accident mass sum a_p log p = {acc:.6f} = n m - w0 log2 + waves: {n*m:.6f} - {w0*math.log(2):.6f} + {waves:.6f} = {n*m - w0*math.log(2) + waves:.6f};  "
              f"unit-circle roots give {cyc:.6f} (= w0 log 2 = {w0*math.log(2):.6f})")
        print(f"        wave series sum_k (-1)^(k-1) P_nk/k truncated at K=1,2,3,6: {[round(s, 6) for s in series]}  (exact waves {waves:.6f});  "
              f"off-circle roots pair as reciprocals: {all(min(abs(1/a - a2) for a2 in off) < 1e-6 for a in off)}")
        sys.stdout.flush()
