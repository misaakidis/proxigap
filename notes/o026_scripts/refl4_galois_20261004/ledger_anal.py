import json, sys, math
from collections import Counter
from sympy import n_order
fn, n0 = sys.argv[1], int(sys.argv[2]); rows = [json.loads(l) for l in open(fn)]
half = n0 // 2; orb = n0 // 2; ncfg = len(rows) * orb; degL = n0 // 8
bad = [r for r in rows if r['steep'] and r['v2'] != (r['w0'] - 4) // 8]
print(f"{fn}: {len(rows)} orbits = {ncfg} configurations; v2(N_L) == (w0-4)/8 on all passing orbits: {not bad}; zero norms: {sum(1 for r in rows if r.get('N') == 0)}")
print("  failing orbits' v2(N_L) -> horizon valuation 8 v2 + 4:", sorted(Counter(8 * r['v2'] + 4 for r in rows if not r['steep']).items()))
free = sum(1 for r in rows if r['odd'] == 1); print(f"  accident-free orbits: {free} ({100*free/len(rows):.1f}%); accident primes per orbit:", sorted(Counter(len(r['fac']) for r in rows).items()))
B = Counter(); Bcfg = Counter()
for r in rows:
    for p, e in r['fac'].items(): B[int(p)] += e * orb; Bcfg[int(p)] += orb
def fdeg(p):   # residue degree of p in L = Q(zeta_{n0/2})^+ : order of p in (Z/half)^x / {+-1}
    if p % half in (1, half - 1): return 1
    o = n_order(p, half); return o if pow(p, o // 2, half) != half - 1 else o // 2
print("  residues of accident primes mod n0/2:", sorted(Counter(p % half for p in B).items()))
print("  residue degrees f:", sorted(Counter(fdeg(p) for p in B).items()), " largest accident prime:", max(B), " number of distinct accident primes:", len(B))
# per-prime test of the expected mass: E[a_p] per configuration = (n0/8) / (p^f - 1)  (degree-1 primes: n0/8 of them, geometric multiplicities)
print("  prime   f   B_p(total mult)   predicted ncfg*(n/8)/(p^f-1)   ratio   #configs hit")
tot_obs = 0.0; tot_pred = 0.0
for p in sorted(B)[:14] + sorted(B)[-3:]:
    f = fdeg(p); pred = ncfg * degL / (p ** f - 1); print(f"  {p:7d} {f:3d} {B[p]:12d} {pred:16.1f} {B[p]/pred:8.3f} {Bcfg[p]:10d}")
for p in B: f = fdeg(p); tot_obs += B[p] * math.log(p); tot_pred += ncfg * degL / (p ** f - 1) * math.log(p)
print(f"  total mass sum B_p log p = {tot_obs:.1f} ; sum over OBSERVED primes of predicted mass = {tot_pred:.1f}")
# Mertens check: cumulative observed mass vs ncfg*(n/8)*sum_{p<=X, p=+-1 mod half} log p/(p-1)  (degree-1 primes only)
from sympy import primerange
Xs = [200, 1000, 10000, 100000, 10 ** 6, 10 ** 7]
cum = []
for X in Xs:
    obs = sum(B[p] * math.log(p) for p in B if p <= X)
    pred = sum(ncfg * degL * math.log(p) / (p ** fdeg(p) - 1) for p in primerange(3, X + 1) if fdeg(p) <= 2)
    cum.append((X, round(obs), round(pred)))
print("  cumulative mass (X, observed, predicted up to X):", cum)
print("  mean log(odd part) per configuration:", sum(math.log(r['odd']) for r in rows) / len(rows))
