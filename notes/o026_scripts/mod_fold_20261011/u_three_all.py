import json, sys, itertools, collections
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from o026kt_square_waves import W_tree
from o026kj_rotation_pencil import energy
n = 64; C = Cyc(n); N2 = 128; M = 6
orient = lambda k, kp: (((k + kp + 2) % N2) >> M) & 1
R = [json.loads(l) for l in open('acc64.jsonl')]
ORBIT = min(tuple(sorted((a * c) % n for c in [1, 13, 29, 33, 45, 53, 61])) for a in range(1, n, 4))
res = collections.Counter(); fam_b = {}
for r in R:
    if not (W_tree(r['cs'], n) == 48 and r['p'] == 3 and r['sk'] == 44): continue
    cs = r['cs']; sk = r['sk']
    key = min(tuple(sorted((a * c) % n for c in cs)) for a in range(1, n, 4))
    E = min(energy(S, n) for S in itertools.combinations(cs, 5))
    c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
    prs = [(a, b) for a, b in itertools.combinations(cs, 2) if (b - a) % n == n // 2]
    A = [p for p in prs if c0 in p][0]; B = [p for p in prs if (c0 + 16) % n in p][0]; T = [p for p in prs if p not in (A, B)][0]
    us = {}
    for L in range(128):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
        lk = dict(zip(cs, ks)); lb = {c: (L >> i) & 1 for i, c in enumerate(cs)}
        h = orient(lk[A[0]], lk[A[1]]) ^ orient(lk[B[0]], lk[B[1]])
        oA, o3 = orient(lk[A[0]], lk[A[1]]), orient(lk[T[0]], lk[T[1]])
        g = lb[c0] ^ lb[(c0 + 16) % n]
        us[L] = (h, oA, o3, g, C.val(C.G(ks)) - (28 + n + E) - sk)
    h0, u0 = us[0][0], us[0][4]
    if key == ORBIT:
        hs = h0 if u0 > 4 else 1 - h0
        for L, (h, oA, o3, g, u) in us.items():
            pred = 4 if h != hs else (36 if g == 0 else (52 if oA == 0 else (68 if o3 == 0 else 60)))
            res[('orbit', pred == u)] += 1
    else:
        act = [u for (h, oA, o3, g, u) in us.values() if u != 4]
        b = (max(act) - 4) // 8 if act else 0
        hs = h0 if u0 > 4 else 1 - h0
        fam_b.setdefault(key, set()).add(b)
        for L, (h, oA, o3, g, u) in us.items():
            res[('handedness law', (4 + 8 * b * (h == hs)) == u)] += 1
print(dict(res)); print('sizes per Galois family:', {k: sorted(v) for k, v in fam_b.items()})
