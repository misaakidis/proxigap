#!/usr/bin/env python3
"""m GROWING WITH n: the m-uniform statement is about max/AVERAGE, and L^2 bounds it by O(p).

GAP.MUNIFORM needs m = 4j up to Theta(n).  The bound from the L^2 transport,
max_z N_m(z) <= sqrt(C(n,m) + C(n,m)^2/p^2), is exponential once m ~ Theta(n) -- but so is
the TRUTH: the average alone is C(n,m)/p^2, which at m = n/2 is about 2^n/(sqrt(n) n^4).
SO "max_z N_m <= poly(n)" IS FALSE AT LARGE m AND CANNOT BE THE TARGET.  The m-uniform
quantity is the CONCENTRATION RATIO

        rho_m  :=  max_z N_m(z)  /  ( C(n,m) / p^2 )        [max over average]

and the SAME L^2 bound controls it, uniformly in m:
        rho_m <= p^2 sqrt(C + C^2/p^2) / C = p sqrt(1 + p^2/C) --> p   once C >> p^2.
So the transport predicts rho_m = O(p) = O(n^2) FOR EVERY m, INCLUDING m ~ Theta(n).
That is an m-uniform POLYNOMIAL bound, which is the shape GAP.MUNIFORM asks for.

WHAT THIS MEASURES.  For each m: the exact max_z N_m(z), the average, rho_m, the L^2
bound on rho_m, and how loose the bound is.  If rho_m stays small (near 1) while the bound
sits near p, the concentration is far better than the bound and the bound is safe; if
rho_m tracks p, the bound is tight and there is no headroom.

METHOD.  Nhat_m(u,v) is the elementary symmetric polynomial e_m of the phases
phi_x = e_p(u x + v x^2), built from prod_x (1 + T phi_x).  Assemble e_m on the full p x p
grid one v-row at a time, then one inverse 2D FFT gives N_m(z) for every z, so max_z is
exact.  sum_z N_m(z) = C(n,m) is the free check.
"""
import sys
import numpy as np
from math import comb

def pf(x):
    f, d = [], 2
    while d*d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p**0.5)+1))
def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//n, p)
            xs = [pow(z, j, p) for j in range(n)]
            if len(set(xs)) == n: return np.array(xs, dtype=np.int64)
    raise RuntimeError

def hist_max(n, p, m, xs, x2, E, u):
    """Exact max_z N_m(z) and sum_z N_m(z)^2, via e_m on the grid then one inverse FFT."""
    G = np.empty((p, p), dtype=np.complex128)
    for v in range(p):
        c = [np.zeros(p, dtype=np.complex128) for _ in range(m+1)]
        c[0][:] = 1.0
        for x, xx in zip(xs.tolist(), x2.tolist()):
            ph = E[(u*x + v*xx) % p]
            for k in range(m, 0, -1):
                c[k] += c[k-1]*ph
        G[:, v] = c[m]
    s2 = (np.abs(G)**2).sum()/p**2
    N = np.fft.ifft2(G).real
    return N.max(), N.sum(), s2

if __name__ == "__main__":
    for n, ms in ((16, list(range(3, 14))), (32, [4, 6, 8, 10, 12, 16, 20, 24, 28])):
        p = next(q for q in range(n*n, 4*n*n) if q % n == 1 and isprime(q))
        xs = mun(n, p); x2 = (xs*xs) % p
        E = np.exp(2j*np.pi*np.arange(p)/p); u = np.arange(p, dtype=np.int64)
        print("=" * 104)
        print(f"n = {n}, p = {p}  (p^2 = {p*p} syndrome cells);  m from {ms[0]} to {ms[-1]}"
              f"   [p = {p} is the L^2 bound's asymptote for rho]")
        print("=" * 104)
        print(f"{'m':>4} {'C(n,m)':>14} {'average':>12} {'max_z N':>10} {'rho=max/avg':>12}"
              f" {'L2 bound':>10} {'looseness':>10} {'C/p^2':>10} {'sumN2/ann':>10}")
        for m in ms:
            mx, tot, s2 = hist_max(n, p, m, xs, x2, E, u)
            cn = comb(n, m)
            assert abs(tot - cn) < 1e-3*max(cn, 1), f"sum = {tot} != C(n,m) = {cn}"
            avg = cn/p**2
            ann = cn + cn*cn/p**2
            rho = mx/avg
            bound = p**2*(ann**0.5)/cn
            print(f"{m:>4} {cn:>14} {avg:>12.4f} {mx:>10.1f} {rho:>12.3f}"
                  f" {bound:>10.1f} {bound/rho:>10.2f} {cn/p**2:>10.4f} {s2/ann:>10.4f}")
            sys.stdout.flush()
        print()
