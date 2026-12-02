import sys, random, numpy as np
sys.path.insert(0, "/home/marios/source/proxigap/experiments")
import dyadic_line_residual_search as S
S.N = 16; N = 16
def split(K, Ts, u, v, p):
    idx, z = S.bad(K, u, v, p)
    inherited, born = set(), set()
    for n, zz in zip(idx, z):
        T = set(Ts[n]); bulk = {x for x in T if (x + N // 2) % N in T}
        (inherited if bulk else born).add(int(zz))
    return len(inherited | born), len(inherited), len(born - inherited)
for p in (97, 1009, 12289, 65537):
    random.seed(p); D, t, Ts, K, free = S.setup(16, 8, 3, p); fidx = np.where(free)[0]
    tot = inh = brn = 0; lines = 0; maxborn = 0
    for _ in range(400):
        pairs = [(int(random.choice(fidx)), random.randrange(p)) for _ in range(5)]
        L = S.line_through(K, pairs, p, D)
        if L is None: continue
        a, b, c = split(K, Ts, *L, p); tot += a; inh += b; brn += c; lines += 1; maxborn = max(maxborn, c)
    print(f"p={p}: per line: challenges {tot/lines:.2f} = inherited (some set has a pair bulk) {inh/lines:.2f} + born only in the pair-free layer {brn/lines:.2f} (max {maxborn})")
