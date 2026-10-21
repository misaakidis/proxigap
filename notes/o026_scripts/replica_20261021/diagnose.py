import itertools, numpy as np, math, json, sys
from collections import Counter, defaultdict
exec(open('pullback32.py').read().split("for name, idx in")[0])
idx = [7, 8, 5, 6]
c0 = list(zip(*[Eq[0][m] for m in idx], *[Eq[1][m] for m in idx]))
isanti = np.array([all(((x + 16) % 32) in set(r) for x in r) for r in Tidx.tolist()])
for p in (97, 353, 577):
    keys = list(zip(*[Ep[p][m] for m in idx])); fib = defaultdict(list)
    for i, k in enumerate(keys): fib[k].append(i)
    kinds = Counter(); zero_fibres = 0; zero_members = 0
    for k, mem in fib.items():
        if len(mem) < 2: continue
        cls = defaultdict(list)
        for i in mem: cls[c0[i]].append(i)
        if len(cls) < 2: continue
        if all(v == 0 for v in k): zero_fibres += 1; zero_members += len(mem)
        reps = [v[0] for v in cls.values()]
        for a_, b_ in itertools.combinations(reps, 2):
            ta, tb = isanti[a_], isanti[b_]
            kind = ('anti-anti' if ta and tb else 'anti-mixed' if (ta or tb) else 'pairs+2-pairs+2')
            kinds[(kind, 'zero' if all(v == 0 for v in k) else 'nonzero')] += len(cls[c0[a_]]) * len(cls[c0[b_]]) * 2
    print(json.dumps(dict(p=p, by_kind={'%s/%s' % kk: v for kk, v in kinds.items()}, zero_value_fibres=zero_fibres, zero_value_members=zero_members,
                          anti_pred=round(int(isanti.sum()) ** 2 / p ** 2, 1))))
