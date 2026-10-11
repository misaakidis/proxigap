"""Bitmask test in additive class coordinates.  Frame: multiply by the inverse of a pair point c (all 4 choices, and both orders),
so c -> 1; relative r = k - 1 for all seven classes; features = digits 2..M-1 of r for each point (pair points first, singles sorted
by (v2(r), r)), plus column parities.  For each family, test whether each bit of beta (u = 4 + 8 beta, or b) is affine (or quadratic)."""
import itertools
import pickle
import sys
import numpy as np
from bitmask_test import affine_ok
from lib import lift_profile, lifted, load, v2

n = int(sys.argv[1])
M = n.bit_length() - 1
a_want = int(sys.argv[2])
rows = [r for r in load(n) if r["a"] == a_want]
W = n // 2 + 2 ** a_want
data = []
for r in rows:
    if r["sk"] != W - 4:
        continue
    cs = r["cs"]
    prs = [(x, y) for x, y in itertools.combinations(cs, 2) if (y - x) % n == n // 2]
    us = set(f - r["sk"] for f in r["fe"])
    for c in [p for pr in prs for p in pr]:
        inv = pow(c, -1, n)
        rel = [((k * inv) % n - 1) % n for k in cs]
        P = [x for x in rel if x % (n // 2) == 0]
        q = [x for x in rel if x % (n // 2) != 0 and any((x + n // 2) % n == y for y in rel)]
        sing = sorted((x for x in rel if x not in P and x not in q), key=lambda x: (v2(x), x))
        q = sorted(q)
        pts = sorted(P) + q + sing
        lin = [(x >> j) & 1 for x in pts for j in range(2, M)]
        cols = [sum((x >> j) & 1 for x in pts) & 1 for j in range(2, M)] + [sum((x >> j) & 1 for x in sing) & 1 for j in range(2, M)]
        if len(us) == 1:
            data.append((lin + cols, next(iter(us))))
print(f"n = {n}, a = {a_want}: {len(data)} framed lift-free equality class sets, u values {sorted(set(d[1] for d in data))}")
X = np.array([d[0] for d in data], dtype=np.uint8)
for bt in range(3):
    y = np.array([((d[1] - 4) // 8 >> bt) & 1 for d in data], dtype=np.uint8)
    print("   beta bit", bt, "affine in class digits:", affine_ok(X, y))
Xq = np.array([d[0] + [x & z for x, z in itertools.combinations(d[0][:len(d[0])], 2)] for d in data], dtype=np.uint8)
for bt in range(3):
    y = np.array([((d[1] - 4) // 8 >> bt) & 1 for d in data], dtype=np.uint8)
    print("   beta bit", bt, "quadratic in class digits:", affine_ok(Xq, y))
