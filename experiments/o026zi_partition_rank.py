#!/usr/bin/env python3
"""o026zi -- the partition rank formula for the bipartite system, and the decomposition it gives.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 14.  Runtime about 2 seconds,
standard library only, seeded.  N = 16, k = 4.  For a partition of the challenges into blocks,
sigma = number of singleton blocks, r = number of blocks of size >= 2, cross = number of rows of
the system of section 6 that are not internal to one block, and
      def(partition) = (sigma + 2 r - 2) k - cross.

[P] The non-trivial solutions have dimension at least max(0, max over partitions of def): the
rows internal to a block B have rank at most (|B| - 2) k.

Claims encoded by the asserts ([M], challenges drawn at random, families of four kinds: uniform,
mixed sizes, two clusters, sunflower; M = 4..7; prime 2147483489 as a stand-in for char 0).
1. Equality holds in every one of 120 families on random 16-point sets and in every one of 120
   families on the smooth domain mu_16.
2. In every deficient family of equal-size sets, a maximising partition has
   (sigma + 2 r)(a - k) < 2 (N - k).  ([P] given equality; see the note.)

The prize is not proved.
"""
import random

BIG = 2147483489

def rank(Mx, p):
    Mx = [r[:] for r in Mx]; rk = 0
    if not Mx: return 0
    for col in range(len(Mx[0])):
        pr = next((i for i in range(rk, len(Mx)) if Mx[i][col] % p), None)
        if pr is None: continue
        Mx[rk], Mx[pr] = Mx[pr], Mx[rk]; inv = pow(Mx[rk][col], -1, p); Mx[rk] = [x * inv % p for x in Mx[rk]]
        for i in range(len(Mx)):
            if i != rk and Mx[i][col] % p: f = Mx[i][col]; Mx[i] = [(x - f * y) % p for x, y in zip(Mx[i], Mx[rk])]
        rk += 1
        if rk == len(Mx): break
    return rk
def system(X, sets, zs, k, p):
    M = len(sets); rows = []
    for xi, x in enumerate(X):
        S = [i for i in range(M) if xi in sets[i]]
        mono = [pow(x, e, p) for e in range(k)]
        for j in S[2:]:
            i1, i2 = S[0], S[1]; row = [0] * (M * k)
            for i, coef in ((i1, zs[i2] - zs[j]), (i2, zs[j] - zs[i1]), (j, zs[i1] - zs[i2])):
                for e in range(k): row[i * k + e] = coef * mono[e] % p
            rows.append(row)
    return rows


def nontriv(X, sets, zs, k, p):
    R = system(X, sets, zs, k, p); M = len(sets)
    return M * k - (rank(R, p) if R else 0) - 2 * k
def families(rnd, N):
    kind = rnd.choice(("uniform", "mixed sizes", "clustered", "sunflower"))
    M = rnd.choice((4, 5, 6, 7))
    if kind == "uniform": return kind, [set(rnd.sample(range(N), rnd.choice((7, 8, 9)))) for _ in range(M)]
    if kind == "mixed sizes": return kind, [set(rnd.sample(range(N), rnd.choice((5, 6, 8, 10, 12)))) for _ in range(M)]
    if kind == "clustered":
        U1 = rnd.sample(range(N), 10); U2 = rnd.sample(range(N), 10)
        return kind, [set(rnd.sample(U1 if i % 2 else U2, 7)) for i in range(M)]
    core = rnd.sample(range(N), 4); rest = [x for x in range(N) if x not in core]
    return kind, [set(core) | set(rnd.sample(rest, 4)) for _ in range(M)]


def partitions(n):
    if n == 0: yield []; return
    for p in partitions(n - 1):
        for i in range(len(p)): yield p[:i] + [p[i] + [n - 1]] + p[i + 1:]
        yield p + [[n - 1]]
def best_partition(sets, k, N):
    M = len(sets); deg = [[i for i in range(M) if x in sets[i]] for x in range(N)]
    rows = sum(max(0, len(S) - 2) for S in deg); best = None
    for P in partitions(M):
        blk = {}
        for b, B in enumerate(P):
            for i in B: blk[i] = b
        internal = 0
        for S in deg:
            cnt = {}
            for i in S: cnt[blk[i]] = cnt.get(blk[i], 0) + 1
            internal += sum(max(0, c - 2) for c in cnt.values())
        sigma = sum(len(B) == 1 for B in P); r = len(P) - sigma
        d = (sigma + 2 * r - 2) * k - (rows - internal)
        if best is None or d > best[0]: best = (d, sigma, r, P)
    return best


if __name__ == "__main__":
    N, k = 16, 4
    rnd = random.Random(3)
    g = next(r for r in range(2, 200) if pow(pow(r, (BIG - 1) // N, BIG), N // 2, BIG) == BIG - 1)
    om = pow(g, (BIG - 1) // N, BIG)
    for label, smooth in (("random points", False), ("smooth domain", True)):
        checked = 0
        for _ in range(120):
            kind, sets = families(rnd, N)
            M = len(sets)
            zs = rnd.sample(range(BIG), M)
            X = [pow(om, i, BIG) for i in range(N)] if smooth else rnd.sample(range(1, BIG), N)
            d, sigma, r, P = best_partition(sets, k, N)
            assert nontriv(X, sets, zs, k, BIG) == max(0, d), (label, kind)
            if d > 0 and len({len(s) for s in sets}) == 1:
                assert (sigma + 2 * r) * (len(sets[0]) - k) < 2 * (N - k)
                checked += 1
        print(f"{label}: partition formula exact in 120/120; block-count bound in {checked}/{checked} deficient families")
    print("PASS")
