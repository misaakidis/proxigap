# The accident mass of a configuration as an exact series.  With c = +-1 (checked), N_n = Res(G'', t^n + 1) = +-prod_alpha (alpha^n + 1), so
#   sum_p a_p log p = log|N_n| - w_0 log 2 = n m_J - w_0 log 2 + sum_{|alpha|>1} log|1 + alpha^-n| + sum_{|alpha|<1} log|1 + alpha^n| + sum_{|alpha|=1} log|1 + alpha^n|,
# m_J = sum_{|alpha|>1} log|alpha| (Jensen).  log(1+x) = sum_k (-1)^(k-1) x^k/k is the geometric-type series in the waves of the roots off the circle;
# the roots on the circle (most of the roots; many are not roots of unity) give the Fourier series log|2cos(n phi/2)| = sum_k (-1)^(k-1) cos(n k phi)/k.
# Measured: no exact alpha <-> 1/conj(alpha) pairing of the off-circle roots; the circle term is not log 2 times a count.
# Checked against exact factored norms at rungs 32, 64, 128.  Runs in about a minute.
import sys, math, cmath
import numpy as np
from shadow import build
from psi import ring
from normG import norm, factor, G2_elem
def ru_order(a, maxd=1024):
    for d in range(1, maxd + 1):
        if abs(a**d - 1) < 1e-7: return d
    return None
for ks in ([1,5,9,13,17], [1,5,9,45,49], [1,37,9,13,17], [1,5,9,13,17,21,25]):
    Q1, Q2, G = build(ks)
    G2 = {e: (a//2, b//2) for e, (a, b) in G.items()}
    lo, hi = min(G2), max(G2)
    al = np.roots([complex(*G2.get(e, (0, 0))) for e in range(hi, lo - 1, -1)]); c = complex(*G2[hi])
    on = [a for a in al if abs(abs(a) - 1) < 1e-6]; out = [a for a in al if abs(a) > 1 + 1e-6]; inn = [a for a in al if abs(a) < 1 - 1e-6]
    mJ = sum(math.log(abs(a)) for a in out)
    paired = all(min(abs(1/np.conj(a) - b) for b in inn) < 1e-5 for a in out) and len(out) == len(inn)
    orders = [ru_order(a) for a in on]; nru = sum(o is None for o in orders)
    print(f"ks={ks}: deg {len(al)}, |c|={abs(c):.0f}, Jensen m_J = {mJ:.5f}; roots: {len(on)} on the circle ({nru} not roots of unity; orders {sorted({o for o in orders if o})}), "
          f"{len(out)} outside, {len(inn)} inside, max |inside| = {max(abs(a) for a in inn):.4f}; outside <-> 1/conj(inside) pairing: {paired}")
    for n in (32, 64, 128):
        R = ring(n); N = norm(G2_elem(n, ks, R), n, R); fac, rest = factor(N, 300000)
        w0 = fac.get(2, 0); odd = {p: e for p, e in fac.items() if p != 2}
        acc = math.log(abs(N)) - w0*math.log(2)
        wav_out = sum(math.log(abs(1 + a**(-n))) for a in out); wav_in = sum(math.log(abs(1 + a**n)) for a in inn)
        circ = sum(math.log(abs(1 + a**n)) for a in on)
        two_power = sum(1 for a, o in zip(on, orders) if o is not None and (o // math.gcd(o, n)) & (o // math.gcd(o, n) - 1) == 0)  # order of alpha^n is a 2-power
        total = n*mJ + wav_out + wav_in + circ
        series = {K: sum((-1)**(k-1) * sum((a**(-n*k) if abs(a) > 1 else a**(n*k)) for a in out + inn).real / k for k in range(1, K+1)) for K in (1, 2, 4, 8, 16)}
        print(f"  n={n}: accidents {odd} (w0={w0}, unfactored {len(str(rest)) if rest>1 else 0} digits); accident mass sum a_p log p = {acc:.5f}")
        print(f"        = n m_J - w0 log2 + waves(out) + waves(in) + circle = {n*mJ:.4f} - {w0*math.log(2):.4f} + {wav_out:.4f} + {wav_in:.4f} + {circ:.4f} = {total - w0*math.log(2):.5f}")
        print(f"        circle term vs log2 * #(roots of unity with alpha^n of 2-power order): {circ:.4f} vs {two_power*math.log(2):.4f}; "
              f"wave series truncations K=1,2,4,8,16: {[round(v, 3) for v in series.values()]} (exact {wav_out + wav_in:.4f})")
        sys.stdout.flush()
