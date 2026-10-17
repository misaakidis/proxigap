"""per-stratum Weyl test at conductor 32: 14-subsets with exactly k antipodal pairs (u = 14 - 2k singles), 3000 sampled per stratum,
untuned (0,1) minor at n = 8: e_8 e_5 - e_6 e_7; normalised Weyl max per stratum over primes p = 1 mod 32 in [PMIN, PMAX]."""
import sys, math, numpy as np
from sympy import primerange
N, t, n = 32, 14, 8
PMIN, PMAX, M = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(3)
def sample_stratum(k, M):
    out = set()
    while len(out) < M:
        cls = rng.permutation(16)
        pairs = cls[:k]; rest = cls[k:]
        u = t - 2 * k
        singles = rng.choice(rest, u, replace=False)
        E = [int(c) for c in pairs] + [int(c) + 16 for c in pairs] + [int(c) + 16 * int(s) for c, s in zip(singles, rng.integers(0, 2, u))]
        out.add(tuple(sorted(E)))
    return np.array(sorted(out), dtype=np.int64)
def records_mod(xs, p):
    E = np.zeros((xs.shape[0], t + 1), dtype=np.int64); E[:, 0] = 1
    for k in range(t):
        x = xs[:, k]
        for j in range(k + 1, 0, -1):
            E[:, j] = (E[:, j] + x * E[:, j - 1]) % p
    return E
def prim_root(p):
    for a in range(2, 10**6):
        r = pow(a, (p - 1) // N, p)
        if pow(r, N // 2, p) != 1: return r
strata = {k: sample_stratum(k, M) for k in range(0, 7)}
stats = {k: [] for k in strata}; base = []; zeros = {k: 0 for k in strata}
for p in primerange(PMIN, PMAX):
    if (p - 1) % N: continue
    r = prim_root(p); pw = np.array([pow(r, m, p) for m in range(N)], dtype=np.int64)
    for k, fam in strata.items():
        E = records_mod(pw[fam], p)
        D = (E[:, n] * E[:, n - 3] - E[:, n - 2] * E[:, n - 1]) % p
        zeros[k] += int(np.count_nonzero(D == 0))
        m = D != 0
        h = np.bincount(D[m], minlength=p).astype(float)
        stats[k].append(np.abs(np.fft.fft(h)[1:]).max() / math.sqrt(m.sum()))
    hb = np.bincount(rng.integers(1, p, size=M), minlength=p).astype(float); base.append(np.abs(np.fft.fft(hb)[1:]).max() / math.sqrt(M))
np_ = len(base)
print(f"{np_} primes; per stratum k pairs (u = 14 - 2k singles): mean / max normalised Weyl sum; total zeros")
for k in strata:
    v = np.array(stats[k]); print(f"  k={k} u={t-2*k}: {v.mean():.2f} / {v.max():.2f}; zeros {zeros[k]}")
print(f"  baseline: {np.mean(base):.2f} / {np.max(base):.2f}")
