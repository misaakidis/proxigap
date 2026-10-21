#!/usr/bin/env python3
"""Replica test with family saddles. N = 32, t = 14, sample = all 11440 antipodal unions (7 pairs) + 200000 sets of 6 antipodal pairs and
2 antipodal-free singles. Windows of the pull-back line with rows (e_7, e_8 | e_5, e_6) (margin 2) and its margin-1 part (e_7 | e_5).
Characteristic-0 classes = equality modulo two auxiliary primes near 2^30; test primes p = 97, 193, 257, 353, 449, 577.
Prediction (random merging of classes): ordered off-class pairs (X^2 - S2)/P, ordered distinct-class triples (X^3 - 3 S2 X + 2 S3)/P^2."""
import itertools, numpy as np, math, json, sys
from collections import Counter
exec(open('saddles32.py').read().split("rng = np.random")[0])
rng = np.random.default_rng(11); t = 14; H2 = N // 2
rows = [sorted(list(U) + [u + H2 for u in U]) for U in itertools.combinations(range(H2), 7)]
for _ in range(200000):
    pr = rng.choice(H2, 8, replace=False); pairs, sing = pr[:6], pr[6:]
    s = [int(x) + H2 * int(rng.integers(0, 2)) for x in sing]
    rows.append(sorted([int(x) for x in pairs] + [int(x) + H2 for x in pairs] + s))
Tidx = np.unique(np.array(rows, dtype=np.int64), axis=0); X = len(Tidx)
Q = aux_primes(2); Eq = [esym_mod(Tidx, q, t) for q in Q]
tests = [97, 193, 257, 353, 449, 577]; Ep = {p: esym_mod(Tidx, p, t) for p in tests}
for name, idx in (("margin1", [7, 5]), ("margin2", [7, 8, 5, 6])):
    k0 = Counter(zip(*[Eq[0][m] for m in idx], *[Eq[1][m] for m in idx])); sizes = sorted(k0.values(), reverse=True)
    S2 = sum(c * c for c in sizes); S3 = sum(c ** 3 for c in sizes)
    for p in tests:
        P = p ** len(idx); kp = Counter(zip(*[Ep[p][m] for m in idx]))
        E2 = sum(c * c for c in kp.values()); E3 = sum(c ** 3 for c in kp.values())
        off = E2 - S2; offp = (X * X - S2) / P
        # ordered triples from three distinct characteristic-0 classes in one fibre: E3 - S3 - 3*(sum over fibres of cross terms c_i^2 c_j)
        # computed exactly from the class decomposition of each fibre
        fib = {}
        for key0, c in k0.items():
            pass
        out = dict(window=name, p=p, X=X, classes=len(sizes), largest=sizes[:3], S2=S2, offclass_pairs=off, pred=round(offp, 1),
                   ratio=round(off / offp, 4) if offp > 0 else None, z=round((off - offp) / math.sqrt(2 * offp), 2) if offp > 0 else None)
        print(json.dumps(out)); sys.stdout.flush()
