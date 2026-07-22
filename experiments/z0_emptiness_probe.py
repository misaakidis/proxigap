#!/usr/bin/env python3
"""
z0_emptiness_probe.py -- is G_bf(0) = 0 a THEOREM or sub-critical gas?

Charge item 2 (union/emptiness bookkeeping agent, 2026-07-22).

QUESTION. blockfree_census_B4.md measured G_bf(0) = 0 identically (no block-free
m-subset M of mu_n has E_w(M) = 0) at n=32, w in {4,5}, every band prime down to
p_min=97.  Is this UNCONDITIONAL, or just the z=0 average being < 1?

DISCRIMINATOR.  The z=0 uniform average is A0 = N_bf(n,m,d0) / p^w.  At n=32 the
smallest band prime p_min=97 already gives A0 ~ 0.1 << 1, so "0 observed" is
consistent with pure sub-criticality and proves nothing.  To decide, we need a
cell with A0 > 1 and check whether G_bf(0) is STILL 0 there.

  n=16, w=3, m=8: d0 = least 2-power > 3 = 4, B = 4.  p_min = 17.
      N_bf(16,8,d0=4) = 10896 (incl-excl below),  p^w = 17^3 = 4913,
      A0 = 10896/4913 = 2.22 > 1.
  If G_bf(0)=0 there DESPITE an average of ~2.2, that is a real obstruction
  (remarkable).  If G_bf(0) ~ 2, it was only the average and NOT special.

Also sweeps n=16 all (m,w) exhaustively over every prime p = 1 mod 16 in a band,
and an n=64 z=0 meet-in-the-middle corroboration.

Everything here is [MEASURED].  No repo files are modified.

Usage:
  python3 experiments/z0_emptiness_probe.py n16
  python3 experiments/z0_emptiness_probe.py n64mitm
"""
import sys, os, math, itertools, json, time
import numpy as np
from sympy import isprime, primitive_root

SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad")
os.makedirs(SCRATCH, exist_ok=True)


def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d  # least power of two strictly > w


def bf_count(n, m, d0):
    """subsets of size m of Z/n with NO full mu_{d0}-coset (residue class mod B=n/d0)."""
    B = n // d0
    total = math.comb(n, m)
    bad = 0
    for j in range(1, B + 1):
        if j * d0 > m:
            break
        bad += (-1) ** (j + 1) * math.comb(B, j) * math.comb(n - j * d0, m - j * d0)
    return total - bad


def order_n_element(p, n):
    assert (p - 1) % n == 0
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    assert pow(h, n // 2, p) != 1
    return h


def n16_exhaustive(band_hi=1000):
    n = 16
    primes = [p for p in range(17, band_hi + 1) if p % n == 1 and isprime(p)]
    print(f"[n=16] primes = 1 mod 16 in [17,{band_hi}]: {primes}")
    # enumerate every subset once as bitmask; precompute exponent lists per mask lazily.
    # We iterate m by combinations to keep block-free test simple.
    results = {}
    for w in (1, 2, 3, 4, 5):
        d0 = d0_of(w)
        B = n // d0
        for m in range(w + 1, n):          # need m > w (k = m-w >= 1); m<n
            if m < d0:
                # cannot even contain a coset; block-free trivially = all; still valid
                pass
            nbf = bf_count(n, m, d0)
            A0_ref = {}
            key = (n, m, w, d0)
            per_p = {}
            for p in primes:
                h = order_n_element(p, n)
                mu = np.array([pow(h, e, p) for e in range(n)], dtype=np.int64)
                # powers mu^j for j=1..w  (n x w)
                powers = np.stack([np.array([pow(int(mu[e]), j, p) for e in range(n)],
                                             dtype=np.int64) for j in range(1, w + 1)], axis=1)
                g0_all = 0     # E_w(M)=0 over ALL M of size m
                g0_bf = 0      # over block-free M
                for M in itertools.combinations(range(n), m):
                    z = powers[list(M)].sum(axis=0) % p
                    if not z.any():
                        g0_all += 1
                        res = np.array(M) % B
                        full = any((res == r).sum() == d0 for r in range(B))
                        if not full:
                            g0_bf += 1
                A0 = nbf / p ** w
                per_p[p] = dict(G0_all=g0_all, G0_bf=g0_bf, A0=round(A0, 4),
                                A0_allstrata=round(math.comb(n, m) / p ** w, 4))
                flag = "  <-- A0>1 test" if A0 > 1 else ""
                print(f"  n16 m={m} w={w} d0={d0} p={p}: "
                      f"G0_bf={g0_bf} G0_all={g0_all}  A0_bf={A0:.3f}{flag}")
            results[f"m{m}_w{w}"] = dict(n=n, m=m, w=w, d0=d0, B=B, N_bf=nbf,
                                         C_nm=math.comb(n, m), per_p=per_p)
    with open(os.path.join(SCRATCH, "z0_emptiness_n16.json"), "w") as f:
        json.dump(results, f, indent=1)
    # summary
    any_bf = [(k, p, d["per_p"][p]["G0_bf"], d["per_p"][p]["A0"])
              for k, d in results.items() for p in d["per_p"]
              if d["per_p"][p]["G0_bf"] > 0]
    maxA0 = max((d["per_p"][p]["A0"], k, p) for k, d in results.items() for p in d["per_p"])
    print(f"\n[n=16 SUMMARY] nonzero-G0_bf cells: {any_bf}")
    print(f"[n=16 SUMMARY] largest z=0 block-free average A0 attained: "
          f"{maxA0[0]} at {maxA0[1]} p={maxA0[2]}")
    return results


def n64_mitm(m=16, wlist=(3, 4, 5), primes=None):
    """z=0 meet-in-the-middle at n=64.  Enumerate over ALL splits a=|M cap A|.
    A = exponents {0..31}, Bhalf = {32..63}.  For each a, key a-subsets of A by
    (p_1..p_w) mod p, match (m-a)-subsets of Bhalf against the negation.  Full &
    exhaustive over size-m subsets of Z/64 (block-free test on the union)."""
    n = 64
    if primes is None:
        primes = [193, 257]   # smallest p = 1 mod 64 : 193, 257, 449, ...
    A = list(range(0, 32)); Bh = list(range(32, 64))
    out = {}
    for w in wlist:
        d0 = d0_of(w); B = n // d0
        nbf = bf_count(n, m, d0)
        for p in primes:
            t0 = time.time()
            h = order_n_element(p, n)
            # mu^j table
            muj = np.empty((n, w), dtype=np.int64)
            for e in range(n):
                me = pow(h, e, p)
                v = 1
                for jj in range(w):
                    v = v * me % p
                    muj[e, jj] = v
            g0_all = 0; g0_bf = 0
            for a in range(0, m + 1):
                if a > 32 or (m - a) > 32:
                    continue
                # side A: dict vector-> list of masks (as tuples)
                from collections import defaultdict
                tableA = defaultdict(list)
                for comb in itertools.combinations(A, a):
                    z = muj[list(comb)].sum(axis=0) % p if a else np.zeros(w, dtype=np.int64)
                    tableA[tuple(int(x) for x in z)].append(comb)
                for comb in itertools.combinations(Bh, m - a):
                    z = muj[list(comb)].sum(axis=0) % p if (m - a) else np.zeros(w, dtype=np.int64)
                    need = tuple(int((-x) % p) for x in z)
                    if need in tableA:
                        for ca in tableA[need]:
                            M = ca + comb
                            g0_all += 1
                            res = np.array(M) % B
                            full = any((res == r).sum() == d0 for r in range(B))
                            if not full:
                                g0_bf += 1
            A0 = nbf / p ** w
            out[f"m{m}_w{w}_p{p}"] = dict(G0_bf=g0_bf, G0_all=g0_all, A0=round(A0, 4),
                                          N_bf=nbf)
            print(f"  n64 MITM m={m} w={w} d0={d0} p={p}: G0_bf={g0_bf} "
                  f"G0_all={g0_all} A0_bf={A0:.4f} [{time.time()-t0:.0f}s]")
    with open(os.path.join(SCRATCH, "z0_emptiness_n64.json"), "w") as f:
        json.dump(out, f, indent=1)
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "n16"
    if cmd == "n16":
        hi = int(sys.argv[2]) if len(sys.argv) > 2 else 260
        n16_exhaustive(band_hi=hi)
    elif cmd == "n64mitm":
        n64_mitm()
    else:
        raise SystemExit(cmd)
