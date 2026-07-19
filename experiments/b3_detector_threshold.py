#!/usr/bin/env python3
"""B3: deployment thresholding for the depth-collapse detector.

The detector (Proxigap/DepthCollapse.lean; tower_detector.py): deg-<=m
polynomial-coset words have depth-2 fold variance EXACTLY 0 across
challenge paths; generic words are strictly variance-positive.  For
deployment we need the exact-zero -> near-zero threshold: how does the
statistic degrade under contamination of the structured word, and is there
a theta window with zero measured false positives/negatives?

Config: mu_24 -> mu_12 -> mu_6 tower over F_1249 (condensate regime,
A = 0.47), V = 10 challenge paths, full-position distances (at toy scale
the level-2 domain has 6 positions; position-subsampling is meaningful
only at deployed n and is left to the protocol write-up).

PREDICTIONS (registered):
  B3a: pure fiber words (even / quarter / mixed sectors): var = 0 exactly;
       every generic family (random, gas-error wt 16, near-codeword wt 4):
       var >= 0.003 — a clean nonempty threshold window at c = 0.
  B3b: contaminated fiber words: var grows with contamination weight c;
       the detector window survives (max_struct < min_generic) for c <= 2
       and closes by c >= 4 — BUT (the M1/M3 trade) by c >= 2 the word's
       LIST has already collapsed (fiber_word_visibility.py: c=2 halves
       it), so the detector only needs to catch c <= 2.
  B3c: recommended theta = geometric mean of the c=2 max and generic min
       separates with 0 FP / 0 FN on 400 fresh words at c <= 2.
"""

import random

import numpy as np

rng = random.Random(83)
P = 1249


def primitive_root(p):
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def lagrange(points, subsets, p):
    subs = list(subsets)
    T = np.zeros((len(subs), len(points), len(subs[0])), dtype=np.int64)
    for s_i, Ts in enumerate(subs):
        for j, tj in enumerate(Ts):
            den = 1
            for l in Ts:
                if l != tj:
                    den = den * (points[tj] - points[l]) % p
            den = pow(den, -1, p)
            for m_ in range(len(points)):
                num = 1
                for l in Ts:
                    if l != tj:
                        num = num * (points[m_] - points[l]) % p
                T[s_i, m_, j] = num * den % p
    return T, np.array(subs)


import itertools

G = primitive_root(P)
Z = pow(G, (P - 1) // 24, P)
X24 = [pow(Z, i, P) for i in range(24)]
X12 = [pow(Z, 2 * i, P) for i in range(12)]
X6 = [pow(Z, 4 * i, P) for i in range(6)]
INV2 = pow(2, -1, P)
E1, I1 = lagrange(X12, itertools.combinations(range(12), 3), P)
E2, I2 = lagrange(X6, itertools.combinations(range(6), 2), P)
PATHS = [(rng.randrange(P), rng.randrange(P)) for _ in range(10)]


def fold(vals, pts, gm):
    h = len(vals) // 2
    return [((vals[j] + vals[j + h]) * INV2
             + gm * (vals[j] - vals[j + h]) * INV2
             * pow(pts[j], -1, P)) % P for j in range(h)]


def dist(vals, E, I):
    fv = np.asarray(vals, dtype=np.int64)
    ev = np.einsum("smk,sk->sm", E, fv[I]) % P
    return len(vals) - (ev == fv).sum(axis=1).max()


def var2(f):
    ds = []
    for g1, g2 in PATHS:
        v1 = fold(f, X24, g1)
        v2 = fold(v1, X12, g2)
        ds.append(dist(v2, E2, I2) / 6)
    return float(np.var(ds))


def fiber_word(z1=0, z2=0):
    e1 = z1 % P
    e2 = (z1 * z1 - z2) * INV2 % P
    base = [(-(pow(a, 8, P) - e1 * pow(a, 7, P) + e2 * pow(a, 6, P))) % P
            for a in X24]
    # random RS_6 coset element on top (stays in the deg-<=8 coset family)
    cs = [rng.randrange(P) for _ in range(6)]
    return [(base[i] + sum(c * pow(X24[i], k, P) for k, c in enumerate(cs)))
            % P for i in range(24)]


def contaminate(f, c):
    f2 = list(f)
    for i in rng.sample(range(24), c):
        f2[i] = (f2[i] + rng.randrange(1, P)) % P
    return f2


def rs_word():
    cs = [rng.randrange(P) for _ in range(6)]
    return [sum(c * pow(x, k, P) for k, c in enumerate(cs)) % P for x in X24]


families = {
    "random": lambda: [rng.randrange(P) for _ in range(24)],
    "gas wt16": lambda: contaminate(rs_word(), 16),
    "near-cw wt4": lambda: contaminate(rs_word(), 4),
}


def main():
    print("B3a: baseline variance distributions (100 words each)")
    struct = [var2(fiber_word(rng.randrange(P), rng.randrange(P)))
              for _ in range(60)] + [var2(fiber_word()) for _ in range(40)]
    print(f"  fiber words: max var = {max(struct):.6f} (predict 0)")
    gmins = {}
    for name, gen in families.items():
        vs = [var2(gen()) for _ in range(100)]
        gmins[name] = min(vs)
        print(f"  {name:12s}: min var = {min(vs):.4f}  "
              f"median = {np.median(vs):.4f}")
    gen_min = min(gmins.values())
    print(f"\nB3b: contamination sweep (100 words per c)")
    cmax = {}
    for c in (1, 2, 3, 4, 6):
        vs = [var2(contaminate(fiber_word(rng.randrange(P), rng.randrange(P)),
                               c)) for _ in range(100)]
        cmax[c] = max(vs)
        print(f"  c={c}: max var = {max(vs):.4f}  median = {np.median(vs):.4f}"
              f"  window open vs generic min {gen_min:.4f}: "
              f"{'YES' if max(vs) < gen_min else 'no'}")
    # B3c: threshold from c<=2
    theta = float(np.sqrt(max(cmax[2], 1e-12) * gen_min))
    fp = fn = 0
    for _ in range(200):
        if var2(families["random"]() if rng.random() < 0.5
                else families["gas wt16"]()) <= theta:
            fp += 1
    for _ in range(200):
        c = rng.choice([0, 1, 2])
        f = fiber_word(rng.randrange(P), rng.randrange(P))
        if var2(contaminate(f, c) if c else f) > theta:
            fn += 1
    print(f"\nB3c: theta = {theta:.5f}: FP = {fp}/200, FN = {fn}/200 "
          f"(predict 0/0)")


if __name__ == "__main__":
    main()
