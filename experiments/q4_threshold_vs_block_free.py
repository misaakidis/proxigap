#!/usr/bin/env python3
"""Is a Q_4 THRESHOLD a better hypothesis than BLOCK-FREE for TARGET.N8?

TARGET.N8 asks max_z N_8(z) <= poly(n) on BLOCK-FREE sets ("contains no full mu_4-coset",
i.e. every coset occupancy k_B <= 3).  The Q_4 stratification showed the annealed excess is
carried by LOW SURFACE ENERGY, localised to about 1% of configurations at Q_4 <= 10, while
BLOCK-FREENESS removes only the Q_4 = 0 stratum -- 2.7e-6 of them at n = 32.  So a Q_4
threshold looks strictly better targeted.  This tests it.

THE TWO FILTERS ARE GENUINELY DIFFERENT, not nested one way:
  BLOCK-FREE   :  every occupied coset has k_B in {1,2,3}          (no full coset anywhere)
  Q_4 >= t     :  sum_B k_B(4-k_B) >= t                            (total surface energy)
Q_4 = 0 means EVERY occupied coset is FULL, i.e. S is block-GENERATED -- so "Q_4 > 0" is
WEAKER than block-free (one full coset plus scatter has Q_4 > 0 but is not block-free).

FIGURE OF MERIT.  TARGET.N8 is a sup statement, so what matters is max_z, and the scale-free
version is the concentration ratio rho = max_z N / (count/p^2).  A better hypothesis gives a
smaller max_z (and smaller rho) for a comparable or larger surviving population.

METHOD.  Bivariate generating function: each mu_4-coset contributes
e_0 + e_1 T y^3 + e_2 T^2 y^4 + e_3 T^3 y^3 + e_4 T^4 (the y-exponent is the surface cost
k(4-k)).  The coefficient of T^m is a polynomial in y; summing its y^Q terms for Q >= t gives
the (u,v) transform of the Q_4 >= t population, and one inverse 2D FFT per threshold gives
max_z exactly.  Block-free is the same product truncated at T^3 per coset.  Counts validated
at (u,v) = (0,0) against direct enumeration of the occupancy profile.
"""
import sys
import numpy as np
from math import comb

COST = [0, 3, 4, 3, 0]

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

def profile_counts(n, m):
    """Exact count of m-subsets by total Q_4, by DP over cosets (no field needed)."""
    nb = n//4
    dp = {(0, 0): 1}
    for _ in range(nb):
        new = {}
        for (a, q), c in dp.items():
            for k in range(5):
                if a+k > m: continue
                key = (a+k, q+COST[k])
                new[key] = new.get(key, 0) + c*comb(4, k)
        dp = new
    out = {}
    for (a, q), c in dp.items():
        if a == m: out[q] = out.get(q, 0) + c
    return out

def run(n, p, m, ts):
    xs = mun(n, p); x2 = (xs*xs) % p
    E = np.exp(2j*np.pi*np.arange(p)/p); u = np.arange(p, dtype=np.int64)
    nb = n//4
    B = [[a + t*nb for t in range(4)] for a in range(nb)]
    QM = 4*m + 1
    Gt = {t: np.zeros((p, p), dtype=np.complex128) for t in ts}
    Gbf = np.zeros((p, p), dtype=np.complex128)
    for v in range(p):
        s_all = []
        for blk in B:
            s = [np.zeros(p, dtype=np.complex128) for _ in range(5)]
            s[0][:] = 1.0
            for idx in blk:
                ph = E[(u*int(xs[idx]) + v*int(x2[idx])) % p]
                for k in range(4, 0, -1):
                    s[k] += s[k-1]*ph
            s_all.append(s)
        # bivariate (T-degree, y-degree)
        acc = {(0, 0): np.ones(p, dtype=np.complex128)}
        for s in s_all:
            new = {}
            for (a, q), arr in acc.items():
                for k in range(5):
                    if a+k > m or q+COST[k] >= QM: continue
                    key = (a+k, q+COST[k])
                    new[key] = new.get(key, 0) + arr*s[k]
            acc = new
        for t in ts:
            col = np.zeros(p, dtype=np.complex128)
            for (a, q), arr in acc.items():
                if a == m and q >= t: col += arr
            Gt[t][:, v] = col
        # block-free: truncate at k<=3
        bf = {0: np.ones(p, dtype=np.complex128)}
        for s in s_all:
            new = {}
            for a, arr in bf.items():
                for k in range(4):
                    if a+k <= m: new[a+k] = new.get(a+k, 0) + arr*s[k]
            bf = new
        Gbf[:, v] = bf.get(m, np.zeros(p, dtype=np.complex128))
    return Gt, Gbf

def report(name, G, p, base):
    N = np.fft.ifft2(G).real
    cnt = N.sum(); mx = N.max()
    N0 = N.copy(); N0[0, 0] = -np.inf
    mxnz = N0.max()
    avg = cnt/p**2
    s2 = (np.abs(G)**2).sum()/p**2
    ann = cnt + cnt*cnt/p**2
    print(f"   {name:>14} {cnt:>13.0f} {cnt/base:>8.5f} {mx:>9.1f} {mxnz:>10.1f}"
          f" {avg:>10.4f} {mx/avg:>10.2f} {s2/ann:>9.4f}")
    return cnt, mx, mxnz, mx/avg

if __name__ == "__main__":
    m = 8
    for n, p in ((16, 257), (32, 1153)):
        base = comb(n, m)
        pcs = profile_counts(n, m)
        ts = [0, 6, 8, 10, 12, 14, 16]
        ts = [t for t in ts if sum(c for q, c in pcs.items() if q >= t) > 0]
        Gt, Gbf = run(n, p, m, ts)
        print(f"\nn = {n}, p = {p}, m = {m}, C(n,m) = {base}")
        print(f"   {'filter':>14} {'count':>13} {'frac':>8} {'max_z':>9} {'max_{z!=0}':>10}"
              f" {'average':>10} {'rho=mx/avg':>10} {'sumN2/ann':>9}")
        report("ALL", np.fft.fft2(np.zeros((p, p))) if False else
               (Gt[0] if 0 in Gt else Gt[min(ts)]), p, base)
        for t in ts:
            if t == 0: continue
            exp = sum(c for q, c in pcs.items() if q >= t)
            c, _, _, _ = report(f"Q_4 >= {t}", Gt[t], p, base)
            assert abs(c-exp) < 1e-3*max(exp, 1), f"count {c} != expected {exp}"
        report("BLOCK-FREE", Gbf, p, base)
        sys.stdout.flush()
