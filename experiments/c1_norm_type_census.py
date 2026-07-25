#!/usr/bin/env python3
"""Norm-TYPE census on the window-both stratum, uniform over Aut-orbits.

Per c1_pi_newton_identity.md 2k, a per-rep RATE is the wrong statistic here: at
n=64 the stratum is dominated by a few Norm types, so 13/800 measured resampling,
not density. The corpus's own W/W_auto/W_both are counts of reps and Norm types.
This measures both, with uniform-over-orbits sampling via the canonical-form test
(experiments/c1_canonical_reps.py) so there is no orbit-size weighting.

Uses Observation B [THM]: Nbeta = Res(Phi_{n/2}, f)^2, so fold OK on `both` is
q | Res(Phi_{n/2}, f) -- one 16x16 determinant instead of a second 32x32.

usage: c1_norm_type_census.py N TARGET_WINDOW_BOTH [SEED]
"""
import sys, random, time, statistics
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c1_canonical_reps import sample_canonical
from c1_chebotarev_char0_lib import fD_of, double_exponents
from c1_pi_newton import norm as pnorm

def odd(m):
    m = abs(m)
    while m and m % 2 == 0: m //= 2
    return m
def isprime(m):
    if m < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if m % p == 0: return m == p
    d = m-1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,m)
        if x in (1,m-1): continue
        for _ in range(r-1):
            x = x*x % m
            if x == m-1: break
        else: return False
    return True
def phid(g, n):
    return all(g.get(e,0) == g.get((e+n//2) % n, 0) for e in range(n))

n = int(sys.argv[1]); TARGET = int(sys.argv[2])
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 11
lo, hi = n*n, 4*n*n
rng = random.Random(SEED); t0 = time.time()
draws = canon = tot = ok = ge = 0
qs = Counter(); types = Counter(); ok_types = Counter(); ok_qs = Counter(); rats = []
LIMIT = 2100

while tot < TARGET and time.time()-t0 < LIMIT:
    draws += 1
    s = sample_canonical(n, rng)
    if s is None: continue
    canon += 1
    f = fD_of(*s)
    if not f: continue
    Na = pnorm(f, n)
    if Na == 0: continue
    q = odd(Na)
    if not (q > 1 and isprime(q) and lo <= q <= hi): continue
    g = double_exponents(f, n)
    if not g or phid(g, n): continue                 # auto2 / fold_char0
    Rh = abs(pnorm(f, n//2))
    if Rh == 0: continue
    tot += 1; qs[q] += 1; types[abs(Na)] += 1
    rats.append(Rh/q)
    if Rh >= q: ge += 1
    if Rh % q == 0:
        ok += 1; ok_types[abs(Na)] += 1; ok_qs[q] += 1

mean_inv = sum(c/q for q, c in qs.items())/max(1, sum(qs.values()))
print(f"n={n}  draws {draws}  canonical {canon} (accept {canon/max(1,draws):.3f}, "
      f"1/phi(n)={2/n:.3f})  window-both {tot}   ({time.time()-t0:.0f}s)")
print(f"  distinct window primes   : {len(qs)}    mean 1/q = {mean_inv:.7f}")
print(f"  distinct |Na| Norm types : {len(types)}")
print(f"  |Res(Phi_{{n/2}},f)|/q     : median {statistics.median(rats):.2f}   "
      f"phi = {ge}/{tot} = {ge/tot:.3f}")
print()
print(f"  per-rep  fold OK : {ok}/{tot} = {ok/tot:.6f}   ({ok/tot/mean_inv:.1f}x mean 1/q)")
print(f"  per-TYPE fold OK : {len(ok_types)}/{len(types)} = {len(ok_types)/max(1,len(types)):.4f}")
print(f"  per-PRIME fold OK: {len(ok_qs)}/{len(qs)} = {len(ok_qs)/max(1,len(qs)):.4f}")
print(f"  fold-OK types    : {dict(ok_types)}")
print(f"  fold-OK primes   : {dict(ok_qs)}")
