"""Step B, a more faithful toy of the rung: (n, N, a) = (32, 16, 5), the bracket edge a = M + 1 with M = 4;  t = 11.
Top stratum: T = (two cosets of mu_4) + (three free points);  28 classes (the choice of the two cosets) - the analogue of C(128,62) -
each with C(24,3) = 2024 members.  For families of lines over F_p: the distinct certificates carried by the top stratum, the number of classes
hit, and K = certificates / 28.   (Only the top stratum is enumerated: 56 672 sets.)"""
import itertools, random, collections, sys
import numpy as np
n, N, a, M = 32, 16, 5, 4; t = N - a; p = 1179649
g = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1); w0 = pow(g, (p - 1) // n, p); X = [pow(w0, i, p) for i in range(n)]
cos = [[c + (n // M) * k for k in range(M)] for c in range(n // M)]
sets = []; cls = []
for ci, (A, B) in enumerate(itertools.combinations(range(n // M), 2)):
    rest = [x for x in range(n) if x not in cos[A] and x not in cos[B]]
    for F in itertools.combinations(rest, 3):
        sets.append(tuple(cos[A] + cos[B] + list(F))); cls.append(ci)
S = np.array(sets); cls = np.array(cls)
E = np.zeros((len(sets), t + 1), dtype=np.int64); E[:, 0] = 1
for c in range(t):
    x = np.array([X[i] for i in S[:, c]], dtype=np.int64)
    for k in range(t, 0, -1): E[:, k] = (E[:, k] + x * E[:, k - 1]) % p
E = (E * np.array([(-1) ** j for j in range(t + 1)], dtype=np.int64)) % p
inv_cache = {}
def functional(vec):
    H = np.zeros((a, t + 1), dtype=np.int64)
    for i in range(a):
        for j in range(t + 1): H[i, j] = vec[i + t - j]
    return (E @ H.T) % p
def certs(u, w):
    Lu, Lw = functional(u), functional(w)
    nz = Lw != 0; has = nz.any(axis=1); piv = nz.argmax(axis=1); idx = np.arange(len(Lu))
    pv = Lw[idx, piv]; inv = np.array([pow(int(v), p - 2, p) if v else 0 for v in pv], dtype=np.int64)
    gam = (-Lu[idx, piv] * inv) % p
    ok = has & (((Lu + gam[:, None] * Lw) % p) == 0).all(axis=1)
    return gam[ok], cls[ok]
if __name__ == "__main__":
    rng = random.Random(2); e = lambda i: [1 if j == i else 0 for j in range(N)]; res = []
    roots = [1, p - 1] + [pow(X[1], q, p) for q in (4, 8, 12)]
    def consider(tag, u, w):
        gm, cl = certs(np.array(u, dtype=np.int64) % p, np.array(w, dtype=np.int64) % p)
        res.append((len(set(gm.tolist())), len(set(cl.tolist())), len(gm), tag, tuple(u), tuple(w)))
    for i, j in itertools.combinations(range(N), 2): consider("monomial pair", e(i), e(j))
    for _ in range(600):
        i, j, k, l = rng.sample(range(N), 4); u = e(i); u[j] = rng.choice(roots); w = e(k); w[l] = rng.choice(roots); consider("two-term", u, w)
    for _ in range(300):
        i, j = rng.sample(range(N // M), 2); u = [0] * N; w = [0] * N          # slot lines: supported on one residue class of indices mod M
        r = rng.randrange(M)
        for q in range(N // M): u[r + M * q] = rng.choice((-1, 0, 1)); w[r + M * q] = rng.choice((-1, 0, 1))
        if any(u) and any(w): consider("one slot mod 4", u, w)
    for _ in range(400):
        u = [rng.choice((-1, 0, 0, 1)) for _ in range(N)]; w = [rng.choice((-1, 0, 0, 1)) for _ in range(N)]
        if any(u) and any(w): consider("sparse random", u, w)
    res.sort(key=lambda r: -r[0])
    print(f"(n,N,a) = ({n},{N},{a}), M = {M}: top stratum {len(sets)} sets in 28 classes; {len(res)} lines")
    for c, ncl, nsets, tag, u, w in res[:12]:
        print(f"   {c:5d} certificates = {c / 28:6.2f} x 28   classes hit {ncl:2d}/28   piercing sets {nsets:6d}   [{tag}]  u={u} w={w}")
    print("best per family:", {tag: max((r[0], r[1]) for r in res if r[3] == tag) for tag in ("monomial pair", "two-term", "one slot mod 4", "sparse random")})
