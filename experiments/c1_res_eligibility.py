"""Fraction phi of window-both reps that clear |Res(Phi_{n/2},f)| >= q at n=32.

If only a fraction phi can possibly satisfy q|Res, the naive model predicts an
overall rate <= phi/q, so the observed 7x excess over 1/q becomes 7/phi over the
size-aware model -- i.e. conditioning makes the excess LARGER, not smaller.
"""
import sys, statistics
from pathlib import Path
sys.path.insert(0, str(Path('experiments').resolve()))
from c1_chebotarev_oddpart import classify, is_prime_odd, iter_orbit_reps
from c1_chebotarev_char0_lib import fD_of
from c1_pi_newton import norm as pnorm

n = 32; lo, hi = n*n, 4*n*n
TARGET = 3000
tot = ge = zero = scanned = 0; rats = []; qs = {}
for ms, ms2 in iter_orbit_reps(n):
    scanned += 1
    c = classify(ms, ms2, n)
    if c is None: continue
    o = int(c["odd"])
    if not (is_prime_odd(o) and lo <= o <= hi): continue
    if c["kind"] != "both": continue
    f = fD_of(ms, ms2); R = abs(pnorm(f, n//2)); tot += 1
    if R == 0: zero += 1; continue
    rats.append(R/o); qs[o] = qs.get(o, 0) + 1
    if R >= o: ge += 1
    if tot >= TARGET: break

phi = ge/tot
mean_inv_q = sum(cnt/q for q, cnt in qs.items())/sum(qs.values())
print(f"n=32  window-both sampled {tot}  (scanned {scanned} reps; Res=0: {zero})")
print(f"  |Res(Phi_16,f)|/q :  median {statistics.median(rats):.3f}   "
      f"mean {statistics.mean(rats):.1f}   max {max(rats):.1f}")
print(f"  phi = frac with |Res| >= q (necessary for q|Res): {ge}/{tot} = {phi:.4f}")
print(f"  mean 1/q over sampled window primes: {mean_inv_q:.6f}")
print()
print(f"  naive model            : rate ~ 1/q            = {mean_inv_q:.6f}")
print(f"  size-aware model       : rate <= phi/q         = {phi*mean_inv_q:.6f}")
print(f"  corpus observed (n=32) : 384/117504            = {384/117504:.6f}")
print(f"  excess over naive      : {(384/117504)/mean_inv_q:.1f}x")
print(f"  excess over size-aware : {(384/117504)/(phi*mean_inv_q):.1f}x")
