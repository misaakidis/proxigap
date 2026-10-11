"""W = 80 two-pair seeds at level 128: dominated vs cancelling (o026lz one-pair values) against the skeleton and u, lift 0 + 2 random lifts."""
import itertools
import pickle
import random
import sys
from collections import Counter
from fastcyc import Fast

n = 128
F = Fast(n)
rows = [r for r in pickle.load(open("c128.pkl", "rb")) if r["a"] == 4]
rng = random.Random(80)
tab = Counter()
for r in rows:
    cs = r["cs"]
    for L in [0] + rng.sample(range(1, 128), 2):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
        G = F.G(ks)
        vG = F.val(G)
        res = []
        for i, j in itertools.combinations(range(7), 2):
            if (cs[j] - cs[i]) % n == n // 2:
                k2 = list(ks)
                k2[j] = (ks[i] + n) % (2 * n)
                h0 = F.G(k2)
                res.append((F.val(h0), F.val(G - h0)))
        dom = any(vr is None or vr > v0 for v0, vr in res)
        canc = all(vG > v0 for v0, _ in res)
        kind = "dominated" if dom else ("cancelling" if canc else "other")
        tab[(r["sk"], kind, r["fe"][L] - r["sk"])] += 1
for k in sorted(tab):
    print("sk %d %-10s u=%d: %d" % (k[0], k[1], k[2], tab[k]))
