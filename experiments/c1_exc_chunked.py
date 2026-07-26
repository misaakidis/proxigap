#!/usr/bin/env python3
"""Memory-lean Exc(p): residue-chunked, for n where n^3 int64 will not fit.

R3_excess materialises all n^3 keys (8 GB at n=1024). This generates the same keys
M times, keeping only those with key % M == r on pass r, so peak memory is n^3/M
at the cost of M passes. Same exact answer.

usage: c1_exc_chunked.py N M p1 [p2 ...]
"""
import sys, time
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from excess_measure_fit import subgroup

def exc_chunked(n, p, M):
    mu = subgroup(n, p).astype(np.int64)
    mu2 = (mu * mu) % p
    s2 = (mu[:, None] + mu[None, :]) % p
    q2 = (mu2[:, None] + mu2[None, :]) % p
    R3 = 0
    for r in range(M):
        keep = []
        for i in range(n):
            s3 = (s2[i][:, None] + mu[None, :]) % p
            q3 = (q2[i][:, None] + mu2[None, :]) % p
            k = (s3 * p + q3).ravel()
            k = k[k % M == r]
            if k.size: keep.append(k)
        if not keep: continue
        keys = np.concatenate(keep); keys.sort()
        cnt = np.diff(np.flatnonzero(np.concatenate(([1], np.diff(keys) != 0, [1]))))
        R3 += int((cnt.astype(np.int64) ** 2).sum())
        del keys, keep
    D3 = 6 * n**3 - 9 * n**2 + 4 * n
    return R3 - D3

if __name__ == "__main__":
    n = int(sys.argv[1]); M = int(sys.argv[2]); ps = [int(x) for x in sys.argv[3:]]
    for p in ps:
        t0 = time.time(); e = exc_chunked(n, p, M)
        print(f"n={n} p={p}  Exc={e}  Exc/n^3={e/n**3:.6f}  ({time.time()-t0:.0f}s)", flush=True)
