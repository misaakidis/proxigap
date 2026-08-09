"""The ideal-norm ledger vs the norm-gcd ledger, at (n=32, m, w).

Usage: python3 orch_ideal_norm_ledger.py [m] [w]   (defaults 6 2)

Reproduces notes/ORCH_ideal_norm_ledger.md.  See orch_ideal_norm_common.py for
the theorem this checks: p is sporadically hot <=> p | N(I(S)) for some S with
I(S) != 0, whereas the gcd of the individual norms is only a MULTIPLE of N(I).
"""
import sys
from math import gcd
from itertools import combinations
from orch_ideal_norm_common import (NN, N16, isprime, factor, prim_root, coeffs,
                                    norm, ideal_norm, orbit_reps)

M = int(sys.argv[1]) if len(sys.argv) > 1 else 6
W = int(sys.argv[2]) if len(sys.argv) > 2 else 2

reps, pop, _ = orbit_reps(M)
print(f"cell n={NN} m={M} w={W}: population {pop}, {len(reps)} affine orbits", flush=True)

lam0 = sum(1 for S in combinations(range(NN), M)
           if all(coeffs(S, k) == [0]*N16 for k in range(1, W+1)))
print(f"Lambda_0 (char-0 solutions, I(S) = 0) = {lam0}", flush=True)

ideal_vals, gcd_vals, worse = {}, {}, 0
for S in reps:
    ide = ideal_norm(S, W)
    g = 0
    for k in range(1, W+1): g = gcd(g, norm(coeffs(S, k)))
    assert ide == 0 or g % ide == 0, (S, ide, g)      # N(I) | gcd_k N(p_k)
    if ide != g: worse += 1
    ideal_vals[ide] = ideal_vals.get(ide, 0) + 1
    gcd_vals[g] = gcd_vals.get(g, 0) + 1

print(f"distinct values: ideal norm {len(ideal_vals)}, gcd of norms {len(gcd_vals)}")
print(f"orbits where N(I) is STRICTLY smaller than gcd_k N(p_k): {worse}/{len(reps)}")
print("  ideal-norm ledger:")
for v in sorted(ideal_vals):
    if v == 0:
        print(f"    N(I) = 0 (char-0 solutions)                orbits: {ideal_vals[v]}")
        continue
    f = factor(v)
    fs = " * ".join(f"{q}^{e}" if e > 1 else str(q) for q, e in sorted(f.items())) or "1"
    print(f"    N(I) = {v:<12} {fs:<26} orbits: {ideal_vals[v]}")

def admissible(vals):
    s = set()
    for v in vals:
        if v: s |= {q for q in factor(v) if q > 2}
    return sorted(q for q in s if (q - 1) % NN == 0)

ip, gp = admissible(ideal_vals), admissible(gcd_vals)
print(f"PREDICTED sporadically-hot set, ideal norm: {ip}")
print(f"PREDICTED by gcd of norms:                  {gp}")
fp = [q for q in gp if q not in ip]
print(f"FALSE POSITIVES of the gcd invariant: {fp}   rate {len(fp)}/{len(gp)}")

# direct exhaustive verification: hot primes, plus every gcd-false-positive
# whose E[N] > 1 (the rest are below the finiteness cutoff and prove nothing)
print("direct exhaustive sweeps:", flush=True)
for q in ip + [x for x in fp if pop / x**W > 1]:
    w = prim_root(NN, q)
    r = [[pow(w, k*j % NN, q) for j in range(NN)] for k in range(1, W+1)]
    cnt = 0
    for S in combinations(range(NN), M):
        ok = True
        for i in range(W):
            if sum(r[i][j] for j in S) % q: ok = False; break
        if ok: cnt += 1
    got, want = cnt > lam0, q in ip
    print(f"  p={q:>4}: G(0) = {cnt:>4}  Lambda_0 = {lam0}  sporadic excess = {cnt-lam0:>4}"
          f"  E[N] = {pop/q**W:8.3f}  ledger said {'HOT ' if want else 'COLD'}"
          f"  {'AGREE' if got == want else '*** DISAGREE ***'}", flush=True)
