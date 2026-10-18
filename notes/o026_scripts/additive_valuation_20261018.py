"""quantised silence test: first-turn minor valuation vs the 2-adic squarefree decomposition L_M = G_0 G_1^2 G_2^4 ...
multisets M of Z/h (mult <= 2), size t; G_0 = singles; level-l singles from the doubles' tower (pairing m ~ m + h/2^l among classes).
Test: v(D) - sum_l 2^l v(T_l), T_l = sum_{m in G_l} y^m, constant on strata (|G_0|, |G_1|, |G_2|, |G_3|)?"""
import sys, collections, numpy as np
sys.path.insert(0, "/tmp/claude-1000/-home-marios-source-proxigap/d934ea8c-62af-4df2-9af8-4af840714102/scratchpad")
h = int(sys.argv[1]); t = int(sys.argv[2]); minor = sys.argv[3]
exec(open("/tmp/claude-1000/-home-marios-source-proxigap/d934ea8c-62af-4df2-9af8-4af840714102/scratchpad/twolevel16.py").read().split("rot = ")[0].replace("h = int(sys.argv[1]); t = h - 2", "h = %d; t = %d" % (h, t)))
F = E.shape[0]
D2 = E[:, t + 2].astype(np.int64); sing = None
# singles mask: recompute from T0? we stored T0 and doubles mask; singles mask needed for levels: derive via a second pass is costly; use T0 directly
def level_sets(dmask):
    """tower of the doubles: returns list of (singles mask at level l) for l = 1, 2, ...; classes live in Z/h, pairing distance h/2^l."""
    out = []; cur = dmask; step = h // 2
    while step >= 1 and cur:
        partner = ((cur >> step) | (cur << (h - step))) & ((1 << h) - 1)   # rotate by step
        paired = cur & partner
        singles = cur & ~paired
        out.append(singles)
        # next level: representatives of paired classes, modulo step: keep classes m < step? classes are mod h; pairs (m, m+step): keep low representative mod (2*step) structure
        rep = 0
        for m in range(h):
            if (paired >> m) & 1 and ((paired >> ((m + step) % h)) & 1) and (m % (2 * step)) < step:
                rep |= 1 << m
        cur = rep; step //= 2
    return out
def Tval(mask, power):
    T = 0
    for m in range(h):
        if (mask >> m) & 1: T ^= Y[(m * power) % h]
    return val(np.array([T], dtype=np.uint64))[0] if T else h
vT0 = val(T0)
n = int(sys.argv[4])
if minor == "true":
    D = clmul_cols(E[:, 2*n], E[:, 2*n - 3]) ^ clmul_cols(E[:, 2*n - 4], E[:, 2*n + 1])
else:
    D = clmul_cols(E[:, n], E[:, n - 3]) ^ clmul_cols(E[:, n - 2], E[:, n - 1])
vD = val(D)
cache = {}
strata = collections.defaultdict(collections.Counter)
for i in range(F):
    if D[i] == 0 or T0[i] == 0: continue
    dm = int(D2[i])
    if dm not in cache:
        levs = level_sets(dm)
        vs = [Tval(levs[l], 1) for l in range(len(levs))]
        sizes = tuple(bin(levs[l]).count("1") for l in range(len(levs)))
        cache[dm] = (vs, sizes)
    vs, sizes = cache[dm]
    pred = int(vT0[i]) + sum((2 ** (l + 1)) * vs[l] for l in range(len(vs)) if vs[l] < h)
    key = (int(u[i]),) + sizes[:3]
    strata[key][int(vD[i]) - pred] += 1
const = sum(1 for k, c in strata.items() if len(c) == 1)
print(f"{minor} minor, n = {n}: strata {len(strata)}, strata where v(D) - prediction is constant: {const}")
for k, c in sorted(strata.items())[:25]:
    print("  ", k, dict(sorted(c.items())))
