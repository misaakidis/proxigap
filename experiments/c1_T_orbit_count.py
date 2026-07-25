"""T measured directly: count Aut-orbits of carrying collisions at a hot prime.

Exc(p) counts triples (x,y,z) in mu_n^3 colliding in (sum, sum of squares) mod p.
Group the COLLIDING PAIRS into orbits under the explicit group
   scaling  e -> c*e  (c a unit, phi(n) of them)   x   translation e -> e+t (n)
and report T = #orbits, orbit sizes, and Exc/T. No aggregate inference.
"""
import sys, itertools
from collections import defaultdict, Counter
sys.path.insert(0,'experiments')
from excess_measure_fit import subgroup

def orbits_at(n, p):
    mu = subgroup(n, p)          # mu[i] = omega^i mod p
    # bucket 3-multisets of EXPONENTS by (sum, sumsq) of the corresponding roots
    buckets = defaultdict(list)
    for T3 in itertools.combinations_with_replacement(range(n), 3):
        s = sum(int(mu[e]) for e in T3) % p
        q = sum(int(mu[e])**2 for e in T3) % p
        buckets[(s, q)].append(T3)
    pairs = []
    for v in buckets.values():
        if len(v) < 2: continue
        for i in range(len(v)):
            for j in range(i+1, len(v)):
                pairs.append(frozenset((v[i], v[j])))
    pairs = set(pairs)
    units = [c for c in range(1, n) if __import__('math').gcd(c, n) == 1]
    seen = set(); sizes = []
    for P in pairs:
        if P in seen: continue
        orb = set()
        A, B = tuple(P)
        for c in units:
            for t in range(n):
                a = tuple(sorted((c*x + t) % n for x in A))
                b = tuple(sorted((c*x + t) % n for x in B))
                orb.add(frozenset((a, b)))
        orb &= pairs
        seen |= orb
        sizes.append(len(orb))
    return len(pairs), sizes

import sys as _s
CASES = [(16,337),(16,257),(32,1217),(32,1249),(32,1409),(32,2113),(64,7937),(64,14657),(64,15809)]
if len(_s.argv)>2: CASES=[(int(_s.argv[1]), int(_s.argv[2]))]
for n, p in CASES:
    npairs, sizes = orbits_at(n, p)
    grp = n * len([c for c in range(1,n) if __import__('math').gcd(c,n)==1])
    print(f"n={n:3d} p={p:5d}   colliding pairs {npairs:6d}   "
          f"T = #Aut-orbits = {len(sizes):3d}")
    print(f"        orbit sizes {dict(Counter(sizes))}   |group| = n*phi(n) = {grp}")
    print(f"        pairs/T = {npairs/max(1,len(sizes)):.1f}      n^2/4 = {n*n//4}")
