"""§57(c): for Lambda_1 the locator of an (M-1)-subset D1 of mu_N, count shifts s in [1, M-1] and beta in F for which
P_s = x^s Lambda_1 mod (x^M - beta) is proportional to the locator of an (M-1)-subset D2 of mu_N (D2 != D1).
f(D1, beta) = 1 + #{s : such D2 exists}.  Safety of the free-row family at the answer point needs f <= 5.
D1 over rotation-orbit representatives.  usage: python3 twisted_shift.py N M p
"""
import sys, itertools
import numpy as np
from collections import defaultdict

N, M, p = map(int, sys.argv[1:4])
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
w = pow(g, (p - 1) // N, p)
dom = [pow(w, i, p) for i in range(N)]
d = M - 1
subs = list(itertools.combinations(range(N), d))


def loc(S):
    c = [1]
    for i in S:
        nc = [0] * (len(c) + 1)
        for t, co in enumerate(c):
            nc[t + 1] = (nc[t + 1] + co) % p
            nc[t] = (nc[t] - dom[i] * co) % p
        c = nc
    return c                     # length M, monic (c[M-1] = 1)


Lall = np.array([loc(S) for S in subs], dtype=np.int64)      # (n, M)
reps, seen = [], set()
for S in subs:
    if S in seen: continue
    seen |= {tuple(sorted((i + r) % N for i in S)) for r in range(N)}
    reps.append(S)

best = (0, None, None); dist = defaultdict(int)
for S in reps:
    L1 = loc(S)
    perbeta = defaultdict(set); perbeta2 = defaultdict(set)
    for s in range(1, M):
        sh = [0] * s + L1                                   # x^s Lambda_1, length M + s
        A = np.array(sh[:M], dtype=np.int64)
        B = np.array(sh[M:] + [0] * (2 * M - len(sh)), dtype=np.int64)
        # Lambda_2 = c (A + beta B): Lambda_2 in span(A, B) and the A-coefficient nonzero.
        # Solve via two coordinates: find (c, cb) with c*A + cb*B = Lambda_2 using positions where [A;B] is invertible.
        pos = None
        for i, j in itertools.combinations(range(M), 2):
            det = (A[i] * B[j] - A[j] * B[i]) % p
            if det: pos = (i, j, det); break
        if pos is None: continue
        i, j, det = pos; di = pow(int(det), p - 2, p)
        c = (Lall[:, i] * B[j] - Lall[:, j] * B[i]) % p * di % p
        cb = (A[i] * Lall[:, j] - A[j] * Lall[:, i]) % p * di % p
        resid = (c[:, None] * A[None, :] + cb[:, None] * B[None, :] - Lall) % p
        ok = np.all(resid == 0, axis=1) & (c != 0)
        for k in np.where(ok)[0]:
            if tuple(subs[k]) == S: continue
            beta = int(cb[k] * pow(int(c[k]), p - 2, p) % p)
            perbeta[beta].add(s); perbeta2[beta].add(tuple(subs[k]))
    # perbeta2: beta -> set of D2 (any shift); a line needs two distinct betas (one per word) sharing D2
    f1 = 1 + max((len(v) for v in perbeta.values()), default=0)
    bs = list(perbeta2.items()); f = 1
    for (b1, s1), (b2, s2) in itertools.combinations(bs, 2):
        f = max(f, 1 + len(s1 & s2))
    dist[(f1, f)] += 1
    if f > best[0] or (f == best[0] and best[1] is None): best = (f, S, f1)
print(f"N={N} M={M} p={p}: reps={len(reps)} (f_one_word, f_line)-distribution={dict(sorted(dist.items()))}; max f_line={best[0]} at D1={best[1]} (its one-word f={best[2]})", flush=True)
