#!/usr/bin/env python3
"""R13's annealed criterion at m = 8, over the FULL prime window. Hot primes were the risk.

The upward transport (L2.GIVES.THE.UPWARD.TRANSPORT) rests on
        sum_z N_m(z)^2  ~  C(n,m) + C(n,m)^2/p^2      [R13's annealed count at m]
which was measured only at the first few primes, at n = 8 and 16.  The observed deviations
were all HOT PRIMES (ratios up to 3.98 at m = 4), so a full-window census is the test that
matters: a bound conditional on R13 is only as good as R13's worst prime.

METHOD, and it is what makes the full window affordable.  Enumerating C(32,8) = 10,518,300
subsets per prime is hopeless across ~40 primes.  But by Parseval
        sum_z N_m(z)^2 = (1/p^2) sum_{u,v} |Nhat_m(u,v)|^2 ,
and Nhat_m(u,v) = sum over m-subsets of e_p(u p_1 + v p_2) is exactly the ELEMENTARY
SYMMETRIC POLYNOMIAL e_m of the n phases phi_x = e_p(u x + v x^2).  Those are built by the
generating product prod_x (1 + T phi_x), so a single pass over x with m running
coefficients gives e_m for every u at once, vectorised.  Cost n*m*p^2 element-ops with no
enumeration, and Nhat_m(0,0) = C(n,m) is a free correctness check at every prime.

WHAT WOULD BREAK THE CHAIN.  If the ratio sum_z N_8^2 / annealed is bounded by a small
constant across the whole window, R13 at m = 8 is safe and the sup bound
max_z N_8 <= sqrt(annealed) ~ C(n,8)/p = poly(n) stands.  If some prime in the window
sends the ratio up by a large or n-growing factor, the transport survives as an inequality
but its input does not, and TARGET.N8 stays out of reach by this route.
"""
import sys
import numpy as np
from math import comb

def pf(x):
    f, d = [], 2
    while d * d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f

def isprime(p): return p > 1 and all(p % d for d in range(2, int(p ** 0.5) + 1))

def full_window(n):
    return [p for p in range(n * n, 4 * n * n + 1) if p % n == 1 and isprime(p)]

def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p - 1) // q, p) != 1 for q in set(pf(p - 1))):
            z = pow(c, (p - 1) // n, p)
            xs = np.array([pow(z, j, p) for j in range(n)], dtype=np.int64)
            if len(set(xs.tolist())) == n: return xs
    raise RuntimeError

def sum_N2(n, p, m):
    """sum_z N_m(z)^2 exactly, via e_m of the phases and Parseval."""
    xs = mun(n, p); x2 = (xs * xs) % p
    E = np.exp(2j * np.pi * np.arange(p) / p)
    u = np.arange(p, dtype=np.int64)
    tot = 0.0
    chk = None
    for v in range(p):
        c = [np.zeros(p, dtype=np.complex128) for _ in range(m + 1)]
        c[0][:] = 1.0
        for x, xx in zip(xs.tolist(), x2.tolist()):
            ph = E[(u * x + v * xx) % p]
            for k in range(m, 0, -1):
                c[k] += c[k - 1] * ph
        tot += (np.abs(c[m]) ** 2).sum()
        if v == 0: chk = c[m][0].real
    return tot / p ** 2, chk

if __name__ == "__main__":
    m = 8
    for n in (16, 32):
        W = full_window(n)
        cn = comb(n, m)
        print("=" * 92)
        print(f"n = {n},  m = {m},  C(n,m) = {cn},  FULL WINDOW p in [{n*n}, {4*n*n}], "
              f"p = 1 mod {n}:  {len(W)} primes")
        print("=" * 92)
        print(f"{'p':>7} {'p/n^2':>6} {'sum N^2':>14} {'annealed':>14} {'ratio':>7}"
              f" {'sqrt(sumN2)':>12} {'C(n,m)/p':>10}")
        rows = []
        for p in W:
            s2, chk = sum_N2(n, p, m)
            assert abs(chk - cn) < 1e-3 * cn, f"e_m(0,0) = {chk} != C(n,m) = {cn}"
            ann = cn + cn * cn / p ** 2
            rows.append((p, s2 / ann))
            print(f"{p:>7} {p/n**2:>6.2f} {s2:>14.1f} {ann:>14.1f} {s2/ann:>7.4f}"
                  f" {s2**0.5:>12.2f} {cn/p:>10.2f}")
            sys.stdout.flush()
        r = [x[1] for x in rows]
        hot = [(p, rr) for p, rr in rows if rr > 1.5]
        print(f"\n  {len(r)} primes.  ratio: min {min(r):.4f}  median {np.median(r):.4f}"
              f"  max {max(r):.4f}  mean {np.mean(r):.4f}")
        print(f"  ratio > 1.5 at: {hot if hot else 'NONE'}")
        print(f"  BOUNDED BY 2 ACROSS THE WHOLE WINDOW: {max(r) < 2.0}\n")
