#!/usr/bin/env python3
"""Block-free R13 at m=8, full window: removing the blocks makes the annealed fit BETTER.

TARGET.N8 is about BLOCK-FREE subsets -- "M contains no full mu_{d0}-coset", d0 = 4 at
w = 2 -- while every previous measurement here used ALL m-subsets.  The transport's
CONCLUSION transfers regardless (sup over block-free <= sup over all), but the annealed
PREDICTION must change, because removing the blocks removes the extremal fibre: the earlier
finding was that max_z N_4(z) = n/4 attained uniquely at z = 0 by exactly the n/4 cosets of
mu_4.  This measures the block-free version directly.

THE GENERATING FUNCTION, and it is cleaner than inclusion-exclusion.  Group mu_n into the
n/4 cosets of mu_4.  "Contains no full block" means AT MOST 3 OF THE 4 ELEMENTS OF EACH
BLOCK.  Since prod_{x in B}(1 + T phi_x) = 1 + e_1 T + e_2 T^2 + e_3 T^3 + e_4 T^4 with
e_4 = prod phi_x, deleting the full-block term deletes exactly the T^4 coefficient, so

        P_bf(T) = prod over blocks ( 1 + e_1 T + e_2 T^2 + e_3 T^3 ) ,

each factor being that block's elementary symmetrics truncated at degree 3.  The
coefficient of T^m is Nhat_m^bf(u,v), and Parseval gives sum_z N_m^bf(z)^2 with no
enumeration.  Free correctness check at every prime: Nhat_m^bf(0,0) must equal the
inclusion-exclusion count C_bf(n,m) = sum_j (-1)^j C(n/4, j) C(n-4j, m-4j).

WHAT IS BEING TESTED.  Whether sum_z N_m^bf(z)^2 is within a constant of its own annealed
value C_bf + C_bf^2/p^2, and whether that constant is better or worse than the 1.68 measured
for all subsets.  Prediction: BETTER, since the blocks were the extremal fibre.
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
def full_window(n): return [p for p in range(n*n, 4*n*n+1) if p % n == 1 and isprime(p)]

def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//n, p)
            xs = [pow(z, j, p) for j in range(n)]
            if len(set(xs)) == n: return xs, z
    raise RuntimeError

def blocks_of(n, p):
    """The n/4 cosets of mu_4 inside mu_n, as index lists. mu_4 = {j : j = 0 mod n/4}."""
    step = n // 4
    return [[a + k*step for k in range(4)] for a in range(step)]

def C_bf(n, m):
    tot = 0
    for j in range(0, m//4 + 1):
        if 4*j > n: break
        tot += (-1)**j * comb(n//4, j) * comb(n - 4*j, m - 4*j)
    return tot

def sum_N2_bf(n, p, m):
    xs, _ = mun(n, p)
    xs = np.array(xs, dtype=np.int64); x2 = (xs*xs) % p
    E = np.exp(2j*np.pi*np.arange(p)/p)
    u = np.arange(p, dtype=np.int64)
    B = blocks_of(n, p)
    tot = 0.0; chk = None
    for v in range(p):
        acc = [np.zeros(p, dtype=np.complex128) for _ in range(m+1)]
        acc[0][:] = 1.0
        for blk in B:
            # block's e_1..e_3 over all u
            e = [np.zeros(p, dtype=np.complex128) for _ in range(4)]
            e[0][:] = 1.0
            for idx in blk:
                ph = E[(u*int(xs[idx]) + v*int(x2[idx])) % p]
                for k in range(3, 0, -1):
                    e[k] += e[k-1]*ph
            # multiply acc by (1 + e1 T + e2 T^2 + e3 T^3), truncated at degree m
            new = [np.zeros(p, dtype=np.complex128) for _ in range(m+1)]
            for a in range(m+1):
                if not acc[a].any(): continue
                for b in range(4):
                    if a + b <= m:
                        new[a+b] += acc[a]*e[b]
            acc = new
        tot += (np.abs(acc[m])**2).sum()
        if v == 0: chk = acc[m][0].real
    return tot/p**2, chk

if __name__ == "__main__":
    m = 8
    for n in (16, 32):
        W = full_window(n)
        cb = C_bf(n, m); call = comb(n, m)
        print("=" * 96)
        print(f"n = {n}, m = {m}: BLOCK-FREE count C_bf = {cb} of C(n,m) = {call}"
              f"  ({100*cb/call:.2f}%)   FULL WINDOW: {len(W)} primes")
        print("=" * 96)
        print(f"{'p':>7} {'p/n^2':>6} {'sum Nbf^2':>14} {'annealed_bf':>14} {'ratio':>7}"
              f" {'all-subset ratio':>17} {'sqrt':>10} {'C_bf/p':>9}")
        rows = []
        for p in W:
            s2, chk = sum_N2_bf(n, p, m)
            assert abs(chk - cb) < 1e-3*cb, f"e_m^bf(0,0) = {chk} != C_bf = {cb}"
            ann = cb + cb*cb/p**2
            rows.append((p, s2/ann))
            print(f"{p:>7} {p/n**2:>6.2f} {s2:>14.1f} {ann:>14.1f} {s2/ann:>7.4f}"
                  f" {'':>17} {s2**0.5:>10.2f} {cb/p:>9.2f}")
            sys.stdout.flush()
        r = [x[1] for x in rows]
        print(f"\n  {len(r)} primes.  BLOCK-FREE ratio: min {min(r):.4f}"
              f"  MEDIAN {np.median(r):.4f}  max {max(r):.4f}  mean {np.mean(r):.4f}")
        print(f"  worst prime: p = {max(rows, key=lambda t: t[1])[0]}")
        print(f"  (all-subset comparison at this n: max was "
              f"{'1.2008' if n==16 else '1.6783'})\n")
