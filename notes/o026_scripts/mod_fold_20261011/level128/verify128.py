"""Verify law128.u_law: (A) on every Galois representative of the level-128 census at every lift; (B) on random Galois images of
representatives (class set and lifts transformed together); (C) on fresh random two-pair class sets with random lifts, certificates
recomputed from scratch (fastcyc), a subset also with the reference implementation Cyc of o026gi."""
import itertools
import os
import pickle
import random
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "experiments"))
from fastcyc import Batch, Fast, emin  # noqa: E402
from law128 import u_law, hand  # noqa: E402

n = 128
t0 = time.time()
rows = pickle.load(open("c128.pkl", "rb"))
lifted = lambda cs, L: [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
bad, tot = 0, 0
stats = Counter()
for r in rows:
    cs, sk = r["cs"], r["sk"]
    for L in range(128):
        ks = lifted(cs, L)
        u = r["fe"][L] - sk
        tot += 1
        if u_law(cs, ks, sk) != u:
            bad += 1
            if bad < 5:
                print("MISMATCH (A)", cs, L, sk, u, u_law(cs, ks, sk))
    stats[(r["a"], sk == 64 + 2 ** r["a"] - 4)] += 1
print(f"(A) {tot} certificates on {len(rows)} representatives: {bad} mismatches [{time.time() - t0:.0f} s]")
print("    families (a, equality):", dict(stats))

rng = random.Random(2026)
bad2 = 0
for _ in range(20000):
    r = rng.choice(rows)
    A = rng.randrange(1, 2 * n, 4)
    L = rng.randrange(128)
    ks = [(A * k) % (2 * n) for k in lifted(r["cs"], L)]
    order = sorted(range(7), key=lambda i: ks[i] % n)
    cs2 = [ks[i] % n for i in order]
    ks2 = [ks[i] for i in order]
    if u_law(cs2, ks2, r["sk"]) != r["fe"][L] - r["sk"]:
        bad2 += 1
print(f"(B) 20000 random Galois images: {bad2} mismatches [{time.time() - t0:.0f} s]")

B, F = Batch(n), Fast(n)
bad3, cnt = 0, 0
fam = Counter()
pairs = [(c, c + 64) for c in range(1, 64, 4)]
for trial in range(600):
    # bias toward the equality bands: choose the pair offset a in {3, 4, 5} uniformly
    a = rng.choice([3, 4, 5])
    while True:
        p, q = rng.sample(pairs, 2)
        if ((q[0] - p[0]) % 64) and ((q[0] - p[0]) % 64 & -((q[0] - p[0]) % 64)) == 2 ** a:
            break
    rest = [pr for pr in pairs if pr not in (p, q)]
    cs = sorted(list(p) + list(q) + [pr[rng.randrange(2)] for pr in rng.sample(rest, 3)])
    sk = F.skeleton_raw(cs) - 20 - emin(cs, n)
    Ls = rng.sample(range(128), 4)
    vg = B.vG(cs, Ls)
    for L, v in zip(Ls, vg):
        u = int(v) - (28 + n + emin(cs, n)) - sk
        cnt += 1
        fam[(a, sk == 64 + 2 ** a - 4)] += 1
        if u_law(cs, lifted(cs, L), sk) != u:
            bad3 += 1
print(f"(C) {cnt} fresh certificates on 600 random class sets: {bad3} mismatches; families {dict(fam)} [{time.time() - t0:.0f} s]")

from o026gi_coset_law import Cyc  # noqa: E402
C = Cyc(n)
named = [((1, 5, 9, 37, 53, 65, 73), (120, 136)), ((1, 17, 21, 25, 29, 65, 81), (112, 120)), ((1, 17, 21, 25, 61, 65, 81), (112, 136)),
         ((1, 5, 29, 69, 81, 93, 113), (120, 136))]
for cs, want in named:
    E5 = emin(cs, n)
    got = set()
    for L in range(0, 128, 9):
        ks = lifted(cs, L)
        fe = C.val(C.G(ks)) - (28 + n + E5)
        sk = F.skeleton_raw(list(cs)) - 20 - E5
        assert u_law(list(cs), ks, sk) == fe - sk, (cs, L)
        got.add(fe)
    assert got == set(want), (cs, got)
print(f"(D) named rows of section 131 with the reference Cyc (15 lifts each): excess pairs as banked, law exact [{time.time() - t0:.0f} s]")
