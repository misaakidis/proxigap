"""(DC) at n'=16, exact int64 arithmetic mod p = 33554273. Near-CA sets U (|U| = m+1) of a pencil Pi: Lambda_U in Pi^perp.
Degenerate: some nonzero functional of Pi supported on <= m-1 labels. Reports max near-CA count over non-degenerate pencils."""
import itertools, random, sys, math, json
import numpy as np
p = 33554273
n, m, restarts, iters, samples = map(int, sys.argv[1:6])
D = m + 2
g = next(pow(a, (p - 1) // n, p) for a in range(2, p) if pow(pow(a, (p - 1) // n, p), n // 2, p) == p - 1)
mu = [pow(g, i, p) for i in range(n)]
def poly(roots):
    f = [1]
    for r in roots:
        f = [0] + f
        for i in range(len(f) - 1): f[i] = (f[i] - r * f[i + 1]) % p
    return f
Us = list(itertools.combinations(range(n), m + 1)); total = len(Us)
LAM = np.array([poly([mu[i] for i in U]) for U in Us], dtype=np.int64)
Ps = list(itertools.combinations(range(n), m - 1))
# for each P: the 3 polys Lambda_P * Y^j, j=0,1,2 (degree <= m+1)
LP = np.zeros((len(Ps), 3, D), dtype=np.int64)
for k, P in enumerate(Ps):
    f = poly([mu[i] for i in P])
    for j in range(3): LP[k, j, j:j + len(f)] = f
def mulmod(A, v):  # A (...,D) int64 < p, v (D,) < p ; exact via splitting v into 2 halves of 13 bits
    lo = v & 0x1FFF; hi = v >> 13
    return ((A @ lo) % p + ((A @ hi) % p) * 8192) % p
def count(Pi):
    a = mulmod(LAM, Pi[0]); b = mulmod(LAM, Pi[1])
    return int(np.sum((a == 0) & (b == 0)))
def degenerate(Pi):
    a = mulmod(LP, Pi[0]); b = mulmod(LP, Pi[1])          # (#P, 3)
    minors = [(a[:, i] * b[:, j] - a[:, j] * b[:, i]) % p for i, j in ((0, 1), (0, 2), (1, 2))]
    return bool(np.any((minors[0] == 0) & (minors[1] == 0) & (minors[2] == 0)))
def null(rows):
    M = [list(map(int, r)) for r in rows]; nc = len(M[0]); rk = 0; piv = []
    for c in range(nc):
        q = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if q is None: continue
        M[rk], M[q] = M[q], M[rk]; inv = pow(M[rk][c], -1, p); M[rk] = [v * inv % p for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(M[i][j] - f * M[rk][j]) % p for j in range(nc)]
        piv.append(c); rk += 1
    out = []
    for fc in [c for c in range(nc) if c not in piv]:
        v = [0] * nc; v[fc] = 1
        for r, pc in zip(M[:rk], piv): v[pc] = (-r[fc]) % p
        out.append(v)
    return out
def pencil(idx):
    ns = null([LAM[i] for i in idx])
    return np.array(ns, dtype=np.int64) if len(ns) == 2 else None
rhostar = 0.56 * math.comb(n, m - 1) / (math.comb(m + 1, 2) * total)
rng = random.Random(7)
# baseline: forced through D-2 random sets
base = {}; nd_frac = 0
for _ in range(samples):
    Pi = pencil(rng.sample(range(total), D - 2))
    if Pi is None: continue
    dg = degenerate(Pi); c = count(Pi)
    if not dg: nd_frac += 1
    base[(c, dg)] = base.get((c, dg), 0) + 1
# adversarial, non-degenerate only
best = 0; finals = []
for r in range(restarts):
    while True:
        idx = rng.sample(range(total), D - 2); Pi = pencil(idx)
        if Pi is not None and not degenerate(Pi): break
    s = count(Pi)
    for it in range(iters):
        cand = list(idx); j = rng.randrange(D - 2)
        if rng.random() < 0.6:
            src = Us[rng.choice(idx)]; k = rng.randrange(m + 1)
            newU = tuple(sorted(set(src) - {src[k]} | {rng.choice([x for x in range(n) if x not in src])}))
            cand[j] = Us.index(newU)
        else:
            cand[j] = rng.randrange(total)
        Pi2 = pencil(cand)
        if Pi2 is None or degenerate(Pi2): continue
        s2 = count(Pi2)
        if s2 >= s: idx, s, Pi = cand, s2, Pi2
    finals.append(s); best = max(best, s)
print(json.dumps({"n": n, "m": m, "p": p, "U_total": total, "rho_star": rhostar, "rho_star_sets": rhostar * total,
                  "forced_baseline": {f"{c}{'D' if d else 'N'}": v for (c, d), v in sorted(base.items())},
                  "nondeg_max": best, "nondeg_finals": sorted(finals, reverse=True), "rho_nondeg": best / total}), flush=True)
