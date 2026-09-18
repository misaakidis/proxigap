"""Step B at toy scale: how many top classes can share one line?   (n, N, a) = (16, 8, 3): the bracket edge a = M + 1 for M = 2.
t = 5.  A piercing set has alpha in {1, 3, 5} unpaired points; alpha = 1 (two antipodal pairs + one free point) is the foldable top stratum,
whose fold is a 3-subset of mu_8: unit U = C(8,3) = 56 (the toy analogue of C(128,62)).  For families of lines over F_p (p = 1179649, accidents
~ 4e-3 per line) we record: distinct certificates, how many come from alpha = 1 / 3 / 5 sets, and K = certificates / U.
Line families: monomial pairs, two-term lines (delta_i + c delta_j, delta_k + c' delta_l) with c, c' in {1,-1,w^k}, palindromic (mirror) lines,
and random sparse {-1,0,1} lines."""
import sys, itertools, random, collections
import numpy as np
sys.path.insert(0, 'experiments')
from ns1006a_section_free_frame import Dom
if __name__ == "__main__":
    n, p, k, a = 16, 1179649, 8, 3
    D = Dom(n, p, k, a); N = D.N; h = n // 2; U = 56
    alpha = np.array([sum(1 for x in T if (x + h) % n not in T) for T in D.Ts])
    def score(u, w):
        g, idx, ca = D.cert(np.array(u, dtype=np.int64) % p, np.array(w, dtype=np.int64) % p, detail=True)
        by = collections.defaultdict(set)
        for gam, i in zip(g.tolist(), idx.tolist()): by[int(alpha[i])].add(gam)
        allg = set(g.tolist())
        return len(allg), {al: len(s) for al, s in sorted(by.items())}, len(idx)
    best = []
    def consider(tag, u, w):
        c, by, sets = score(u, w)
        best.append((c, tag, by, sets, tuple(u), tuple(w)))
    e = lambda i: [1 if j == i else 0 for j in range(N)]
    for i, j in itertools.combinations(range(N), 2): consider("monomial pair", e(i), e(j))
    wroots = [1, p - 1] + [pow(D.pts[1], q, p) for q in (2, 4, 6)]
    rng = random.Random(1)
    for _ in range(1500):
        i, j, kk, l = rng.sample(range(N), 4); c1, c2 = rng.choice(wroots), rng.choice(wroots)
        u = e(i); u[j] = c1; w = e(kk); w[l] = c2; consider("two-term", u, w)
    for _ in range(800):
        u = [rng.choice((-1, 0, 1)) for _ in range(N // 2)]; u = u + u[::-1]
        w = [rng.choice((-1, 0, 1)) for _ in range(N // 2)]; w = w + [-x for x in w[::-1]]
        if any(u) and any(w): consider("palindromic", u, w)
    for _ in range(1500):
        u = [rng.choice((-1, 0, 0, 1)) for _ in range(N)]; w = [rng.choice((-1, 0, 0, 1)) for _ in range(N)]
        if any(u) and any(w): consider("sparse random", u, w)
    best.sort(key=lambda r: -r[0])
    print(f"(n,N,a) = ({n},{N},{a}), t = {D.t}; unit U = C(8,3) = {U}; {len(best)} lines scored")
    seen = collections.Counter()
    for c, tag, by, sets, u, w in best[:14]:
        print(f"   {c:4d} certificates = {c / U:4.2f} U   [{tag:13s}] by alpha {by}  ({sets} piercing sets)   u={u} w={w}")
    print("best per family:", {tag: max(r[0] for r in best if r[1] == tag) for tag in ("monomial pair", "two-term", "palindromic", "sparse random")})
