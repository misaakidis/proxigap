import sys, time, collections, numpy as np
h = int(sys.argv[1]); t = h - 2; mask = (1 << h) - 1
def clmul_vec(A, c):
    r = np.zeros_like(A)
    for k in range(h):
        if (c >> k) & 1: r ^= (A << k) & mask
    return r
def clmul_cols(A, B):
    r = np.zeros_like(A)
    for k in range(h):
        r ^= np.where((B >> k) & 1, (A << k) & mask, 0).astype(A.dtype)
    return r
def ypow(m):
    v = 1
    for b in range(h.bit_length()):
        if (m >> b) & 1: v = int(clmul_vec(np.array([v], dtype=np.uint64), 1 | (1 << (1 << b)))[0])
    return v
def val(x):
    x = x.astype(np.int64); v = np.full(x.shape, h, dtype=np.int64); nz = x != 0
    v[nz] = np.log2(x[nz] & -x[nz]).astype(np.int64); return v
Y = [ypow(m) for m in range(h)]
# columns: e_0..e_t, T0, doubles mask, #singles
W = t + 4
states = {0: np.zeros((1, W), dtype=np.uint64)}; states[0][0, 0] = 1
t0 = time.time()
for m in range(h):
    new = {}; remaining = h - 1 - m
    for s, P in states.items():
        for c in (0, 1, 2):
            s2 = s + c
            if s2 > t or t - s2 > 2 * remaining: continue
            Q = P
            for _ in range(c):
                Q2 = Q.copy(); Q2[:, 1:t + 1] ^= clmul_vec(Q[:, :t], Y[m]); Q = Q2
            if c == 1:
                Q = Q.copy(); Q[:, t + 1] ^= np.uint64(Y[m]); Q[:, t + 3] += np.uint64(1)
            if c == 2:
                Q = Q.copy(); Q[:, t + 2] |= np.uint64(1 << m)
            new.setdefault(s2, []).append(Q)
    states = {s: np.concatenate(v, axis=0) for s, v in new.items()}
E = states[t]; F = E.shape[0]
T0 = E[:, t + 1]; D2 = E[:, t + 2].astype(np.int64); u = E[:, t + 3].astype(np.int64)
rot = ((D2 >> (h // 2)) | (D2 << (h // 2))) & mask
U1 = D2 & ~rot
T1 = np.zeros(F, dtype=np.uint64)
for m in range(h):
    T1 ^= np.where((U1 >> m) & 1, np.uint64(Y[m]), np.uint64(0)).astype(np.uint64)
nU1 = np.array([bin(x).count("1") for x in U1])
print(f"h={h}: {F} multisets, {time.time()-t0:.0f} s")
vT0, vT1 = val(T0), val(T1)
for n in range(2, (t - 1) // 2 + 1):
    D = clmul_cols(E[:, 2*n], E[:, 2*n - 3]) ^ clmul_cols(E[:, 2*n - 4], E[:, 2*n + 1])
    vD = val(D)
    print(f" n={n}:")
    for uu in sorted(set(u.tolist())):
        sel = (u == uu) & (D != 0) & (T0 != 0)
        if not sel.any(): continue
        d = vD[sel] - vT0[sel]; v1 = vT1[sel]
        law2 = np.mean(d == 2 * v1); 
        byv = collections.defaultdict(set)
        for a, b in zip(d.tolist(), v1.tolist()): byv[b].add(a)
        zsel = (u == uu) & (D == 0)
        print(f"   u={uu}: P(v(D)-v(T0) = 2 v(T1)) = {law2:.3f}; diffs by v(T1): " + "; ".join(f"{b}:{sorted(s)[:6]}" for b, s in sorted(byv.items())[:8]) + f"; first-turn zeros {int(zsel.sum())}")
