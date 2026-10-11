import json, sys, itertools, collections
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from o026kj_rotation_pencil import energy
n = 64; C = Cyc(n); N2 = 128; M = 6
orient = lambda k, kp: (((k + kp + 2) % N2) >> M) & 1
R = [json.loads(l) for l in open('acc64.jsonl')]
ORBIT = min(tuple(sorted((a * c) % n for c in [1, 13, 29, 33, 45, 53, 61])) for a in range(1, n, 4))
data = []
for r in R:
    cs = r['cs']
    if min(tuple(sorted((a * c) % n for c in cs)) for a in range(1, n, 4)) != ORBIT: continue
    E = min(energy(S, n) for S in itertools.combinations(cs, 5))
    c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
    rows = []
    for L in range(128):
        ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
        rows.append((L, C.val(C.G(ks)) - (28 + n + E) - r['sk']))
    data.append((cs, c0, rows))
# candidate g: lift(c0 + 16 i) xor lift(c0 + 16 j) for the four octagon points; candidate o: orientation of pair (c0 + 16 i, c0 + 16 i + 32)
best = collections.Counter()
for gi, gj, oi in itertools.product(range(4), range(4), range(2)):
    if gi == gj: continue
    ok = 0
    for cs, c0, rows in data:
        idx = {c: i for i, c in enumerate(cs)}
        prsT = [(a, b) for a, b in itertools.combinations(cs, 2) if (b - a) % n == n // 2 and a not in [(c0 + 16 * j) % n for j in range(4)]][0]
        u0 = rows[0][1]
        def feats(L):
            lb = lambda c: (L >> idx[c]) & 1
            lk = lambda c: c + n * lb(c)
            A = ((c0) % n, (c0 + 32) % n); B = ((c0 + 16) % n, (c0 + 48) % n)
            h = orient(lk(A[0]), lk(A[1])) ^ orient(lk(B[0]), lk(B[1]))
            P = [(c0 + 16 * j) % n for j in range(4)]
            g = lb(P[gi]) ^ lb(P[gj])
            oo = orient(lk(P[oi]), lk((P[oi] + 32) % n))
            o3 = orient(lk(prsT[0]), lk(prsT[1]))
            return h, g, oo, o3
        h0 = feats(0)[0]; hs = h0 if u0 > 4 else 1 - h0
        for L, u in rows:
            h, g, oo, o3 = feats(L)
            pred = 4 if h != hs else (36 if g == 0 else (52 if oo == 0 else (68 if o3 == 0 else 60)))
            ok += pred == u
    best[(gi, gj, oi)] = ok
print(sorted(best.items(), key=lambda kv: -kv[1])[:5], 'of', 128 * len(data))
