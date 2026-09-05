"""O026 §105 — full spark at prime-power order: the joint-depth law.

DFT minors det(zeta^{t k})_{t in T, k in C} at N = 2^{m+1} with pair-free rows T and fold-injective columns C (both are the
same condition: no two entries congruent mod N/2).
(a) n = 2, exact law [P]: the minor vanishes iff v_2(t - t') + v_2(c - c') >= m + 1 (N = 16, 32 exhaustive).
(b) n = 3, 4 [finite]: every vanishing minor has max over row pairs and column pairs of v_2(dt) + v_2(dc) >= m + 2
    (N = 32 and 64, sampled columns); so the joint-depth condition "v_2(dt) + v_2(dc) <= m for all pairs" is a sufficient
    condition for nonvanishing in all data, and is not necessary (one-gap columns violate it and never vanish, §99).
(c) odd prime powers [finite]: at N = 27 (n <= 3) and N = 25 (n <= 3) no minor with fold-injective rows and columns vanishes;
    at N = 25 no minor with fold-injective rows vanishes at all.
Full spark in the naive sense fails already at n = 2; the structured families are where Chebotarev survives.
"""
import numpy as np, itertools
rng = np.random.default_rng(5)
def v2(x): x = int(x); return 0 if x == 0 else (x & -x).bit_length() - 1
def minors(N, p, n, colsample=None, rowsample=None):
    q = N//p; w = np.exp(2j*np.pi/N); cs = np.array([c for c in range(1, N) if c % p])
    rows = [[s + q*e for s, e in zip(S, eps)] for S in itertools.combinations(range(q), n) for eps in itertools.product(range(p), repeat=n)]
    cols = [C for C in itertools.combinations(range(N), n) if len(set(k % q for k in C)) == n]
    if colsample and len(cols) > colsample: cols = [cols[i] for i in rng.choice(len(cols), colsample, replace=False)]
    if rowsample and len(rows) > rowsample: rows = [rows[i] for i in rng.choice(len(rows), rowsample, replace=False)]
    R = np.array(rows); bad = []
    for C in cols:
        M = w**(np.einsum('c,rn,m->rcnm', cs, R, np.array(C)) % N); d = np.abs(np.linalg.det(M)).max(1)
        for r in np.nonzero(d < 1e-7)[0]: bad.append((tuple(int(x) for x in R[r]), C))
    return len(rows), len(cols), bad
def depth(T, C): return max(v2(t - t2) + v2(c - c2) for t, t2 in itertools.combinations(T, 2) for c, c2 in itertools.combinations(C, 2))
# (a)
for N in (16, 32):
    m = N.bit_length() - 2; nr, nc, bad = minors(N, 2, 2); badset = set(bad)
    q = N//2; rows = [[s + q*e for s, e in zip(S, eps)] for S in itertools.combinations(range(q), 2) for eps in itertools.product(range(2), repeat=2)]
    cols = [C for C in itertools.combinations(range(N), 2) if len(set(k % q for k in C)) == 2]
    for T in rows:
        for C in cols:
            assert ((tuple(T), C) in badset) == (depth(T, C) >= m + 1)
    print(f"(a) N={N} n=2: minor vanishes iff v2(dt)+v2(dc) >= m+1 = {m+1}  ({len(bad)} vanishing of {nr*nc}) [P]")
# (b)
for N, n, cs_, rs_ in ((32, 3, 300, None), (64, 3, 120, 2000), (32, 4, 100, 2000)):
    m = N.bit_length() - 2; nr, nc, bad = minors(N, 2, n, cs_, rs_)
    ds = [depth(T, C) for T, C in bad]
    assert bad and min(ds) >= m + 2, (N, n, min(ds) if ds else None)
    print(f"(b) N={N} n={n}: {len(bad)} vanishing minors among {nr}x{nc}; every one has joint depth >= m+2 = {m+2} (min {min(ds)})")
# (c)
for N, p, n in ((27, 3, 2), (27, 3, 3), (25, 5, 2), (25, 5, 3)):
    nr, nc, bad = minors(N, p, n, colsample=600 if N == 27 and n == 3 else None)
    assert not bad
    print(f"(c) N={N} n={n}: no vanishing minor with fold-injective rows and columns ({nr}x{nc})")
print("OK")
