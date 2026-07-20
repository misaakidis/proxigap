"""DECISIVE TEST for notes/targetE_excess_classes.md: does the excess class count
stay in single digits at n = 256, 512, or grow like n?

Single digits -> the classes are few enough to classify explicitly (same argument
shape as Condensate.lean + Converse.lean, one level up).
Growth ~ n     -> the orbit decomposition is bookkeeping and the idea dies.

Checked BEFORE building on it, unlike the n^{1/3} fit (a8a6038).

Method: sort-based bucketing.  C(514,3) = 22.5M triples, so no dicts -- build
int64 keys e1*p + e2, sort, take runs of length >= 2.
"""
import sys, numpy as np
sys.path.insert(0, "experiments")
from collections import defaultdict
from vacuity import Harness, require_prime

def isprime(m):
    if m < 2: return False
    for q in range(2, int(m**0.5) + 1):
        if m % q == 0: return False
    return True

def setup(p, n):
    g = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, n // q, p) != 1 for q in {2}))
    return np.array([pow(g, j, p) for j in range(n)], dtype=np.int64)

def excess_classes(p, n):
    H = setup(p, n); H2 = (H * H) % p
    keys = []; trips = []
    for i in range(n):
        j = np.arange(i, n)
        for jj in j:
            k = np.arange(jj, n)
            e1 = (H[i] + H[jj] + H[k]) % p
            e2 = (H2[i] + H2[jj] + H2[k]) % p
            keys.append(e1 * p + e2)
            trips.append(np.stack([np.full(k.size, i), np.full(k.size, jj), k], 1))
    keys = np.concatenate(keys); trips = np.concatenate(trips)
    order = np.argsort(keys, kind="stable")
    keys = keys[order]; trips = trips[order]
    bnd = np.flatnonzero(np.diff(keys)) + 1
    groups = np.split(np.arange(keys.size), bnd)
    orb = defaultdict(int); npair = 0
    for gidx in groups:
        if gidx.size < 2: continue
        mem = [tuple(int(x) for x in trips[t]) for t in gidx]
        for A in mem:
            for B in mem:
                if A == B: continue
                npair += 1
                best = None
                for sh in range(n):
                    sA = tuple(sorted((x + sh) % n for x in A))
                    sB = tuple(sorted((x + sh) % n for x in B))
                    for c in ((sA, sB), (sB, sA)):
                        if best is None or c < best: best = c
                orb[best] += 1
    return npair, len(orb)

H = Harness("excess class count at large n", informative="excess is nonempty")
H.expect("n=128,p=16001", ok=True)     # known: 3 classes
print(f"{'n':>5}{'p':>9}{'s/sqrt p':>10}{'multiset pairs':>16}{'CLASSES':>9}")
CASES = [(128, 16001)]
for n in (256, 512):
    tgt = n * n
    cs = [q for q in range(tgt // 2, tgt * 2) if isprime(q) and (q - 1) % n == 0]
    cs.sort(key=lambda q: abs(q - tgt))
    CASES += [(n, q) for q in cs[:3] if q != 65537]      # 65537 Fermat: excluded
for (n, p) in CASES:
    require_prime(p)
    npair, ncls = excess_classes(p, n)
    H.row(f"n={n},p={p}", informative=(npair > 0), ok=True, data={"classes": ncls})
    print(f"{n:>5}{p:>9}{n/p**0.5:>10.3f}{npair:>16}{ncls:>9}", flush=True)
raise SystemExit(H.report(verbose=False))
