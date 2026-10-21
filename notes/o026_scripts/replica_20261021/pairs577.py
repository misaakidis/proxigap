import itertools, numpy as np, json
from collections import defaultdict, Counter
exec(open('pullback32.py').read().split("for name, idx in")[0])
idx = [7, 8, 5, 6]
c0 = list(zip(*[Eq[0][m] for m in idx], *[Eq[1][m] for m in idx]))
rowsT = [tuple(r) for r in Tidx.tolist()]
def rel(A, B):
    sA, sB = set(A), set(B); out = []
    for s in range(1, 32, 2):
        for k in range(32):
            if {(s * x + k) % 32 for x in sA} == sB: out.append((s, k))
    return out
for p in (577, 97):
    keys = list(zip(*[Ep[p][m] for m in idx])); fib = defaultdict(list)
    for i, k in enumerate(keys): fib[k].append(i)
    rels = Counter(); n = 0; shared = Counter()
    for k, mem in fib.items():
        cls = defaultdict(list)
        for i in mem: cls[c0[i]].append(i)
        if len(cls) < 2: continue
        reps = [v[0] for v in cls.values()]
        for a_, b_ in itertools.combinations(reps, 2):
            A, B = rowsT[a_], rowsT[b_]; r = rel(A, B)
            rels['affine-related' if r else 'unrelated'] += 1
            shared[len(set(A) & set(B))] += 1; n += 1
    print(json.dumps(dict(p=p, colliding_class_pairs=n, relation=dict(rels), overlap_hist=dict(sorted(shared.items())))))
