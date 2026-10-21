import itertools, numpy as np, json
from collections import defaultdict, Counter
exec(open('pullback32.py').read().split("for name, idx in")[0])
idx = [7, 8, 5, 6]; p = 577
c0 = list(zip(*[Eq[0][m] for m in idx], *[Eq[1][m] for m in idx]))
rowsT = [tuple(r) for r in Tidx.tolist()]
w = omega(p); pw = [pow(w, i, p) for i in range(N)]
def esy(S, mmax):
    e = [1] + [0] * mmax
    for x in S:
        for m in range(mmax, 0, -1): e[m] = (e[m] + pw[x] * e[m - 1]) % p
    return e
def rank_mod(M):
    M = [r[:] for r in M]; r = 0; cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; inv = pow(M[r][c], p - 2, p)
        M[r] = [x * inv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r
def struct(T):
    s = set(T); pairs = sorted(x for x in T if x < 16 and x + 16 in s); sing = sorted(x for x in T if (x + 16) % 32 not in s)
    return pairs, sing
keys = list(zip(*[Ep[p][m] for m in idx])); fib = defaultdict(list)
for i, k in enumerate(keys): fib[k].append(i)
stats = Counter(); examples = []
for k, mem in fib.items():
    cls = defaultdict(list)
    for i in mem: cls[c0[i]].append(i)
    if len(cls) < 2: continue
    reps = [v[0] for v in cls.values()]
    for a_, b_ in itertools.combinations(reps, 2):
        A, B = rowsT[a_], rowsT[b_]; I = sorted(set(A) & set(B)); dA = sorted(set(A) - set(B)); dB = sorted(set(B) - set(A)); d = len(dA)
        eI = esy(I, 14); HI = [[eI[m - i] if 0 <= m - i <= len(I) else 0 for i in range(1, d + 1)] for m in idx]
        r = rank_mod(HI); ea, eb = esy(dA, d), esy(dB, d); delta = [(ea[i] - eb[i]) % p for i in range(1, d + 1)]
        pa, sa = struct(A); pb, sb = struct(B)
        stats[(d, r, sum(1 for x in delta if x == 0))] += 1
        if len(examples) < 6 and d <= 4: examples.append(dict(d=d, rankHI=r, delta_zero_coords=sum(1 for x in delta if x == 0), A_pairs=pa, A_singles=sa, B_pairs=pb, B_singles=sb))
print(json.dumps({'(d, rank H_I, zero coords of delta)': {str(k): v for k, v in sorted(stats.items())}}))
for e in examples: print(json.dumps(e))
