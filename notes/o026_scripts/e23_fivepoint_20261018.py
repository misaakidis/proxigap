"""pair-free 5-subsets U of mu_N with e_2(U) = e_3(U) = 0 (two 31-bit proxy primes), N = 32, 64, 128; chunked."""
import sys, itertools, numpy as np
from sympy import nextprime
N = int(sys.argv[1]); h = N // 2
def primes():
    q, out = 2**31, []
    while len(out) < 2:
        q = nextprime(q)
        if (q - 1) % N == 0: out.append(q)
    return out
PR = []
for p in primes():
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // N, p)
        if pow(r, N // 2, p) != 1: break
    PR.append((p, np.array([pow(r, m, p) for m in range(N)], dtype=np.int64)))
classes = np.array(list(itertools.combinations(range(h), 5)), dtype=np.int64)
sheets = np.array(list(itertools.product((0, 1), repeat=5)), dtype=np.int64)
total = 0; hits = []
for i0 in range(0, classes.shape[0], 20000):
    C = classes[i0:i0 + 20000]
    EXP = (C[:, None, :] + h * sheets[None, :, :]).reshape(-1, 5)
    ok = np.ones(EXP.shape[0], dtype=bool)
    for p, pw in PR:
        X = pw[EXP]
        e = np.zeros((EXP.shape[0], 4), dtype=np.int64); e[:, 0] = 1
        for k in range(5):
            for j in range(3, 0, -1):
                e[:, j] = (e[:, j] + X[:, k] * e[:, j - 1]) % p
        ok &= (e[:, 2] == 0) & (e[:, 3] == 0)
    total += EXP.shape[0]
    for E in EXP[ok][:5]: hits.append(E.tolist())
    if ok.any(): print("hits in chunk", i0, int(ok.sum()), flush=True)
print(f"N = {N}: {total} pair-free 5-sets; solutions of e_2 = e_3 = 0: {len(hits)} (first: {hits[:5]})")
