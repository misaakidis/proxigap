"""n=64 falsifier: measure phi (eligible fraction) and the raw fold-OK rate.

Prediction from the ceiling table: ceiling 6^{phi(n/2)} = 6^16 = 2.8e12 vs window
max 4n^2 = 16384, so phi(64) should be ~1 and the raw / conditional excesses must
converge. Typical-size heuristic: |Res| ~ 6^{phi(m)/2} = 6^8 = 1.7e6 vs q ~ 8192,
i.e. median |Res|/q ~ 200 (cf. measured 0.061 at n=16, 0.170 at n=32).
"""
import sys, statistics, time
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path('experiments').resolve()))
from c1_chebotarev_oddpart import classify, is_prime_odd, iter_orbit_reps
from c1_chebotarev_char0_lib import fD_of
from c1_pi_newton import norm as pnorm

n = 64; lo, hi = n*n, 4*n*n
TARGET = int(sys.argv[1]) if len(sys.argv) > 1 else 1200
t0 = time.time()
scanned = tot = ge = zero = ok = 0
rats = []; qs = Counter(); gas_shapes = Counter(); pos = []

def omega_of(n, q):
    for a in range(2, 500):
        w = pow(a, (q-1)//n, q)
        if pow(w, n, q) == 1 and pow(w, n//2, q) != 1: return w

def cond_deg(f, n):
    best = 1; d = 1
    while d <= n:
        if all(sum(v for e, v in f.items() if e % d == r) == 0 for r in range(d)): best = d
        d *= 2
    return best

for ms, ms2 in iter_orbit_reps(n):
    scanned += 1
    c = classify(ms, ms2, n)
    if c is None: continue
    o = int(c["odd"])
    if not (is_prime_odd(o) and lo <= o <= hi): continue
    if c["kind"] != "both": continue
    f = fD_of(ms, ms2)
    R = abs(pnorm(f, n//2)); tot += 1; qs[o] += 1
    if R == 0: zero += 1
    else:
        rats.append(R/o)
        if R >= o: ge += 1
    isok = (int(c["Nb"]) % o == 0); ok += isok
    if (o-1) % n == 0:
        w = omega_of(n, o)
        if w:
            ords = []
            for j in range(n):
                x = pow(w, j, o)
                if sum(cc*pow(x, e, o) for e, cc in f.items()) % o == 0:
                    t = 1; y = x
                    while y != 1: y = y*x % o; t += 1
                    ords.append(t)
            d = cond_deg(f, n)
            gas = tuple(sorted(x for x in ords if x > d))
            gas_shapes[gas] += 1
            if isok: pos.append((dict(f), o, ords, d, gas))
    if tot >= TARGET: break

phi = ge/max(1, tot-zero)
mean_inv = sum(cnt/q for q, cnt in qs.items())/sum(qs.values())
rate = ok/tot
print(f"n=64  scanned {scanned} reps -> window-both {tot}  ({time.time()-t0:.0f}s)")
print(f"  window primes seen: {len(qs)}   mean 1/q = {mean_inv:.6f}")
print(f"  |Res(Phi_32,f)|/q : median {statistics.median(rats):.1f}  "
      f"mean {statistics.mean(rats):.1f}  min {min(rats):.4f}   (Res=0: {zero})")
print(f"  phi = frac |Res| >= q :  {ge}/{tot-zero} = {phi:.4f}   <-- predicted ~1")
print(f"  fold OK (q|Nbeta)     :  {ok}/{tot} = {rate:.5f}")
print(f"  excess over naive     :  {rate/mean_inv:.1f}x")
print(f"  excess over size-aware:  {rate/(phi*mean_inv):.1f}x")
print(f"  gas shapes: {dict(gas_shapes.most_common(10))}")
print(f"  positives logged: {len(pos)}")
for f,q,o,d,g in pos[:10]: print(f"     q={q} d={d} gas={g} orders={sorted(o)}")
