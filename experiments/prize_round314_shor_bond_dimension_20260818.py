"""Refined law. Write r = 2^e * m with m odd. Claim: the low e qubits are FROZEN (the residue
mod 2^e is determined), so they carry no entanglement; the entanglement is carried entirely by
the ODD part m. Predicted Schmidt rank across the cut after k most-significant qubits:
      rank_k = min( 2^k , 2^(v-k-e) , m , S )       S = #support = #{ j < 2^v : j = j0 mod r }
"""
import numpy as np
def ranks(v, r, j0):
    amp = np.zeros(1 << v); amp[j0 % r :: r] = 1.0; amp /= np.linalg.norm(amp)
    out = []
    for k in range(1, v):
        s = np.linalg.svd(amp.reshape(1 << k, 1 << (v-k)), compute_uv=False)
        out.append(int((s > 1e-9*s[0]).sum()))
    return out
def pred(v, r, j0):
    e = 0; m = r
    while m % 2 == 0: m //= 2; e += 1
    S = len(range(j0 % r, 1 << v, r))
    return [min(1 << k, max(1, 1 << max(0, v-k-e)), m, S) for k in range(1, v)]

bad = 0; tot = 0
for v in (8, 10, 12):
    for r in range(1, 40):
        for j0 in (0, 1, 5):
            if r >= (1 << v): continue
            tot += 1
            a, b = ranks(v, r, j0), pred(v, r, j0)
            if a != b:
                bad += 1
                if bad <= 8: print(f"MISMATCH v={v} r={r} j0={j0}\n  meas {a}\n  pred {b}")
print(f"\n{tot-bad}/{tot} agree   (mismatches: {bad})")
print("\nmax bond dimension vs odd part of r  (v=12):")
for r in (1,2,4,8,16,3,6,12,24,5,10,20,7,14,28,15,30,21,35):
    m = r
    while m % 2 == 0: m //= 2
    print(f"  r={r:3d} = 2^k * {m:3d}   max Schmidt rank = {max(ranks(12, r, 1)):3d}   odd part = {m:3d}"
          f"   {'OK' if max(ranks(12,r,1)) == min(m, len(range(1%r,1<<12,r))) else 'CHECK'}")

# ---- the published small-N Shor demonstrations, scored by the law ----
def order(a, N):
    x, r = a % N, 1
    while x != 1: x = x*a % N; r += 1
    return r
print("\npublished small-N Shor demonstrations, scored by 314-A:")
print(f"{'N':>5}{'a':>4}{'r=ord(a)':>10}{'odd part m':>12}{'max bond dim':>14}")
for N, a in [(15,7),(15,2),(15,4),(15,11),(21,2),(21,4),(21,5),(35,3),(35,2),(143,5)]:
    from math import gcd
    if gcd(a,N) != 1: continue
    r = order(a, N); m = r
    while m % 2 == 0: m //= 2
    print(f"{N:>5}{a:>4}{r:>10}{m:>12}{m:>14}")
