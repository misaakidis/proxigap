"""(DC) test: labels mu_n', functionals on F[Y]_{<=m+1} (dim m+2), pencils Pi (2 functionals).
U = (m+1)-subsets, Lambda_U in Pi^perp  <=>  Pi subset span(ev_U).  Non-degenerate: no nonzero functional of Pi lies in span(ev_P), |P| = m-1."""
import itertools, random, sys, math
import numpy as np
p = 998244353
n, m = int(sys.argv[1]), int(sys.argv[2])
D = m + 2                                   # ambient dimension
g = pow(3, (p - 1) // n, p); mu = [pow(g, i, p) for i in range(n)]
def poly(roots):
    f = [1]
    for r in roots:
        f = [0] + f
        for i in range(len(f) - 1): f[i] = (f[i] - r * f[i + 1]) % p
    return f
Us = list(itertools.combinations(range(n), m + 1))
LAM = np.array([poly([mu[i] for i in U]) for U in Us], dtype=object)      # (#U, D)
LAMi = np.array(LAM.tolist(), dtype=np.int64)
EV = np.array([[pow(x, j, p) for j in range(D)] for x in mu], dtype=np.int64)  # ev_x as row vector on coefficient space
def count(Pi):           # Pi: 2 x D int64
    A = (LAMi @ Pi[0]) % p; B = (LAMi @ Pi[1]) % p   # products < 2^60? LAMi < p, Pi < p, D terms: use object fallback
    return int(np.sum((A == 0) & (B == 0)))
def count_safe(Pi):
    A = [sum(int(a) * int(b) for a, b in zip(row, Pi[0])) % p for row in LAM]
    B = [sum(int(a) * int(b) for a, b in zip(row, Pi[1])) % p for row in LAM]
    return sum(1 for x, y in zip(A, B) if x == 0 and y == 0)
def rank(rows):
    M = [list(map(int, r)) for r in rows]; rk = 0; nc = len(M[0])
    for c in range(nc):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], -1, p); M[rk] = [v * inv % p for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(M[i][j] - f * M[rk][j]) % p for j in range(nc)]
        rk += 1
    return rk
def nondegenerate(Pi):
    for P in itertools.combinations(range(n), m - 1):
        if rank([Pi[0], Pi[1]] + [EV[i] for i in P]) < m + 1: return False
    return True
def null(rows):          # basis of {x : rows x = 0}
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
def pencil_through(idx):  # Pi = annihilator of span(Lambda_U for U in idx) (needs D-2 independent)
    ns = null([LAM[i] for i in idx])
    return np.array(ns, dtype=object) if len(ns) == 2 else None
total = len(Us)
rhostar = 0.56 * math.comb(n, m - 1) / (math.comb(m + 1, 2) * total)
print(f"n'={n} m={m}: #U={total}, threshold rho*={rhostar:.4f} (= {rhostar*total:.0f} sets)")
rng = random.Random(1)
# random pencils
print("random:", [count_safe(np.array([[rng.randrange(p) for _ in range(D)] for _ in range(2)], dtype=object)) for _ in range(3)])
# extreme-moment pencils: [Y^0] - c[Y^{D-1}], [Y^{D-2}] - c'[Y^{D-1}]
best = (0, None)
for c in set(pow(x, 1, p) for x in mu) | {(-x) % p for x in mu}:
    for c2 in [0, 1, mu[1], (-1) % p]:
        f1 = [0] * D; f1[0] = 1; f1[D - 1] = (-c) % p
        f2 = [0] * D; f2[D - 2] = 1; f2[D - 1] = (-c2) % p
        Pi = np.array([f1, f2], dtype=object); k = count_safe(Pi)
        if k > best[0]: best = (k, (c, c2))
print("extreme-moment pencils: max count", best[0], "rho", round(best[0] / total, 5))
# adversarial: pencils through D-2 chosen sets; hill climb on count among nondegenerate
def score(idx):
    Pi = pencil_through(idx)
    if Pi is None: return -1, None
    return count_safe(Pi), Pi
bestall = 0; bestnd = 0; log = []
for restart in range(int(sys.argv[3])):
    idx = rng.sample(range(total), D - 2); s, Pi = score(idx)
    for it in range(int(sys.argv[4])):
        j = rng.randrange(D - 2); cand = list(idx)
        # biased move: replace by a set sharing many points with the others
        base = Us[rng.choice(idx)]; pool = [k for k in range(total) if len(set(Us[k]) & set(base)) >= m - 1] if rng.random() < 0.5 else range(total)
        cand[j] = rng.choice(list(pool)); s2, Pi2 = score(cand)
        if s2 >= s: idx, s, Pi = cand, s2, Pi2
    nd = nondegenerate(Pi) if Pi is not None else False
    bestall = max(bestall, s)
    if nd: bestnd = max(bestnd, s)
    log.append((s, nd))
print("adversarial finals (count, nondegenerate):", sorted(log, reverse=True)[:12])
print(f"max count all={bestall}  max count nondegenerate={bestnd}  rho_nd={bestnd/total:.5f}  vs rho*={rhostar:.4f}")
