import itertools, math, time, sys
import numpy as np
from perline_lib import setup
def moments(n, m, h, p, D):
    sets = list(itertools.combinations(range(n), m))
    R = n + h
    M = np.zeros((len(sets), R), dtype=np.int64)
    for row, A in enumerate(sets):
        xs = [D[i] for i in A]
        acc = [0] * R
        for a in xs:
            z = 1
            for b in xs:
                if b != a: z = z * (a - b) % p
            c = pow(z, p - 2, p); pw = 1
            for r in range(R):
                acc[r] = (acc[r] + c * pw) % p; pw = pw * a % p
        M[row] = acc
    return M
def count_bad(M, p, a, b, d, c, h):
    s1 = M[:, a:a + h]
    s2 = (M[:, b:b + h] + c * M[:, d:d + h]) % p
    nz = np.any(s2 != 0, axis=1)
    ok = nz.copy()
    for i in range(h):
        for j in range(i + 1, h):
            ok &= ((s1[:, i] * s2[:, j] - s1[:, j] * s2[:, i]) % p) == 0
    rows = np.nonzero(ok)[0]
    gam = set()
    for r in rows:
        j = int(np.nonzero(s2[r])[0][0])
        gam.add((-int(s1[r, j])) * pow(int(s2[r, j]), p - 2, p) % p)
    return len(gam)
n = 16
p, D = setup(n, 30)
t0 = time.time()
for k in (8, 4):
    for m in range(k + 2, min(n, k + 7)):
        h = m - k
        M = moments(n, m, h, p, D)
        best = (0, None); mono = 0
        for a in range(k, n):
            for b in range(k, n):
                for d in range(k, n):
                    if d == b: continue
                    for ci in range(n + 1):
                        c = 0 if ci == n else D[ci]
                        if c == 0 and d < b: continue
                        cnt = count_bad(M, p, a, b, d, c, h)
                        if c == 0: mono = max(mono, cnt)
                        if cnt > best[0]: best = (cnt, (a, b, d, ci))
        print(f"n=16 k={k} m={m} h={h} delta={1-m/n:.4f}: max over lines (x^a, x^b + c x^d), c in mu_16 or 0: {best[0]} at {best[1]}; monomial max {mono}; [{time.time()-t0:.0f}s]", flush=True)
