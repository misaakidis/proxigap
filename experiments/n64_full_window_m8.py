#!/usr/bin/env python3
"""n = 64, m = 8, FULL prime window: does the worst-case annealed ratio keep growing?

The open question from the n = 16 and n = 32 censuses: the worst-case ratio
sum_z N_8(z)^2 / annealed grew 1.20 -> 1.68 (all subsets) and 1.09 -> 1.58 (block-free)
while the MEDIANS stayed near 1.  Two points cannot separate a bounded constant from slow
growth, and the whole L^2 upward transport is conditional on that constant being bounded.
n = 64 is the test.

WHY SAMPLING IS SOUND HERE AND WAS NOT BEFORE.  Extracting Exc_4 earlier needed M_4 to
sub-0.1% because Exc_4 was ~1% of M_4, and sampling failed (it produced negative Exc_4).
The quantity here is the RATIO ITSELF, which is order 1, so a few tenths of a percent
suffices.  Method: sum over all (u,v) = row(v=0) + sum over v != 0 of row(v), where
row(v) = sum_u |e_m(u,v)|^2 is EXACT in u by one pass over the blocks.  The v = 0 row is
computed exactly (it is also the validation row, since e_m(0,0) = C or C_bf), and the
remaining p-1 rows are sampled uniformly and scaled -- unbiased.

BOTH VARIANTS IN ONE PASS.  Per block the four phases give e_1..e_4; the ALL-SUBSETS
generating factor is 1 + e_1 T + e_2 T^2 + e_3 T^3 + e_4 T^4 and the BLOCK-FREE factor is
the same with the T^4 term dropped, so two accumulators share all the phase work.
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
def full_window(n): return [p for p in range(n*n, 4*n*n+1) if p % n == 1 and isprime(p)]
def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//n, p)
            xs = [pow(z, j, p) for j in range(n)]
            if len(set(xs)) == n: return np.array(xs, dtype=np.int64)
    raise RuntimeError
def C_bf(n, m):
    return sum((-1)**j * comb(n//4, j) * comb(n-4*j, m-4*j) for j in range(m//4 + 1))

def rows(n, p, m, vlist, xs, x2, E, u):
    """For each v in vlist return (row_all, row_bf) = sum_u |e_m|^2 for both variants."""
    step = n // 4
    B = [[a + k*step for k in range(4)] for a in range(step)]
    out = []
    for v in vlist:
        e_all = [np.zeros(p, dtype=np.complex128) for _ in range(m+1)]
        e_bf  = [np.zeros(p, dtype=np.complex128) for _ in range(m+1)]
        e_all[0][:] = 1.0; e_bf[0][:] = 1.0
        for blk in B:
            s = [np.zeros(p, dtype=np.complex128) for _ in range(5)]
            s[0][:] = 1.0
            for idx in blk:
                ph = E[(u*int(xs[idx]) + int(v)*int(x2[idx])) % p]
                for k in range(4, 0, -1):
                    s[k] += s[k-1]*ph
            for acc, top in ((e_all, 4), (e_bf, 3)):
                new = [np.zeros(p, dtype=np.complex128) for _ in range(m+1)]
                for a in range(m+1):
                    if not acc[a].any(): continue
                    for b in range(top+1):
                        if a+b <= m: new[a+b] += acc[a]*s[b]
                acc[:] = new
        out.append(((np.abs(e_all[m])**2).sum(), (np.abs(e_bf[m])**2).sum(),
                    e_all[m][0].real, e_bf[m][0].real))
    return out

if __name__ == "__main__":
    n, m, NV = 64, 8, 64
    W = full_window(n)
    call, cb = comb(n, m), C_bf(n, m)
    print(f"n = {n}, m = {m}: C(n,m) = {call}, C_bf = {cb} ({100*cb/call:.2f}%)")
    print(f"FULL WINDOW p in [{n*n}, {4*n*n}], p = 1 mod {n}: {len(W)} primes; "
          f"{NV} sampled v-rows per prime plus the exact v=0 row")
    print(f"{'p':>7} {'p/n^2':>6} {'ratio all':>10} {'ratio bf':>9} {'C_bf/p':>10}")
    ra, rb = [], []
    for p in W:
        xs = mun(n, p); x2 = (xs*xs) % p
        E = np.exp(2j*np.pi*np.arange(p)/p); u = np.arange(p, dtype=np.int64)
        r0 = rows(n, p, m, [0], xs, x2, E, u)[0]
        assert abs(r0[2]-call) < 1e-3*call, f"e_m(0,0)={r0[2]} != {call}"
        assert abs(r0[3]-cb) < 1e-3*cb, f"e_m^bf(0,0)={r0[3]} != {cb}"
        vs = np.random.default_rng(p).choice(np.arange(1, p), size=NV, replace=False)
        rr = rows(n, p, m, vs.tolist(), xs, x2, E, u)
        sa = (r0[0] + (p-1)*np.mean([x[0] for x in rr]))/p**2
        sb = (r0[1] + (p-1)*np.mean([x[1] for x in rr]))/p**2
        aa = call + call*call/p**2; ab = cb + cb*cb/p**2
        ra.append(sa/aa); rb.append(sb/ab)
        print(f"{p:>7} {p/n**2:>6.2f} {sa/aa:>10.4f} {sb/ab:>9.4f} {cb/p:>10.1f}")
        sys.stdout.flush()
    for nm, r, prev in (("ALL SUBSETS", ra, "1.20 -> 1.68"), ("BLOCK-FREE", rb, "1.09 -> 1.58")):
        print(f"\n{nm}: {len(r)} primes.  min {min(r):.4f}  MEDIAN {np.median(r):.4f}"
              f"  max {max(r):.4f}  mean {np.mean(r):.4f}")
        print(f"   worst prime p = {W[int(np.argmax(r))]} at p/n^2 = {W[int(np.argmax(r))]/n**2:.2f}")
        print(f"   n=16 -> n=32 worst-case trend was {prev}; n=64 worst case is {max(r):.4f}")
