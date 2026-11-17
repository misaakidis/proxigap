#!/usr/bin/env python3
"""o026zk -- rigidity percolates: a rigid core forces every challenge that shares k doubly covered points with it.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 12.  Runtime about 1 second,
standard library only, seeded.

[P] (any evaluation set, any field).  In the system of section 6, call a set I of challenges
trivial if P_i = P_0 + z_i V for all i in I.  If I is trivial and A_j has at least k points lying
in at least two of the A_i, i in I, then I + j is trivial: at such a point collinearity gives
P_j(x) = P_0(x) + z_j V(x), and a polynomial of degree < k with k roots is 0.
[P] If M' challenges are trivial then the pencil has correlated agreement on at least
a - t/(M' - 1) points, t = N - a: off the common agreement set each point lies in at most one A_i.

Claims encoded by the asserts.
1. [T] N = 16, k = 4, a = 9, p = 97, ten challenges on the smooth domain, 100 seeded families:
   a rigid initial core exists, and in every case the full solution space restricted to the
   percolation closure of the core has dimension exactly 2k (only the trivial solutions).
2. [M] N = 256, rate 1/4, random families of 60 sets of density alpha (pure combinatorics): the
   smallest initial core whose closure reaches 54 of the 60 sets is at most 4, 6, 11 for
   alpha = 0.50, 0.40, 0.30, below the Schubert count 2(1 - rho)/(alpha - rho) = 6, 10, 30.

The prize is not proved.
"""
import random

def rank(Mx, p):
    Mx = [r[:] for r in Mx]; rk = 0
    if not Mx: return 0
    for col in range(len(Mx[0])):
        pr = next((i for i in range(rk, len(Mx)) if Mx[i][col] % p), None)
        if pr is None: continue
        Mx[rk], Mx[pr] = Mx[pr], Mx[rk]; inv = pow(Mx[rk][col], -1, p); Mx[rk] = [x * inv % p for x in Mx[rk]]
        for i in range(len(Mx)):
            if i != rk and Mx[i][col] % p: f = Mx[i][col]; Mx[i] = [(x - f * y) % p for x, y in zip(Mx[i], Mx[rk])]
        rk += 1
        if rk == len(Mx): break
    return rk
def system(X, sets, zs, k, p):
    M = len(sets); rows = []
    for xi, x in enumerate(X):
        S = [i for i in range(M) if xi in sets[i]]
        mono = [pow(x, e, p) for e in range(k)]
        for j in S[2:]:
            i1, i2 = S[0], S[1]; row = [0] * (M * k)
            for i, coef in ((i1, zs[i2] - zs[j]), (i2, zs[j] - zs[i1]), (j, zs[i1] - zs[i2])):
                for e in range(k): row[i * k + e] = coef * mono[e] % p
            rows.append(row)
    return rows


def nullspace(R, ncols, p):
    R = [r[:] for r in R]; piv = []; rk = 0
    for c in range(ncols):
        pr = next((i for i in range(rk, len(R)) if R[i][c] % p), None)
        if pr is None: continue
        R[rk], R[pr] = R[pr], R[rk]; inv = pow(R[rk][c], -1, p); R[rk] = [x * inv % p for x in R[rk]]
        for i in range(len(R)):
            if i != rk and R[i][c] % p: f = R[i][c]; R[i] = [(x - f * y) % p for x, y in zip(R[i], R[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(ncols) if c not in piv]; basis = []
    for f in free:
        v = [0] * ncols; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-R[i][f]) % p
        basis.append(v)
    return basis
def closure(sets, core, k):
    I = set(core); changed = True
    while changed:
        changed = False
        for j in range(len(sets)):
            if j in I: continue
            cov = sum(1 for x in sets[j] if sum(1 for i in I if x in sets[i]) >= 2)
            if cov >= k: I.add(j); changed = True
    return I
def trivial_on(basis, idx, k, p):
    """dimension of the solution space restricted to the challenges idx (trivial solutions give exactly 2k)"""
    rows = [[v[i * k + e] for i in idx for e in range(k)] for v in basis]
    return rank(rows, p) if rows else 0


if __name__ == "__main__":
    rnd = random.Random(17)
    N, k, a, p = 16, 4, 9, 97
    g = next(r for r in range(2, p) if pow(pow(r, (p - 1) // N, p), N // 2, p) == p - 1)
    om = pow(g, (p - 1) // N, p)
    X = [pow(om, i, p) for i in range(N)]
    done = 0
    for _ in range(100):
        M = 10
        sets = [set(rnd.sample(range(N), a)) for _ in range(M)]
        zs = rnd.sample(range(p), M)
        basis = nullspace(system(X, sets, zs, k, p), M * k, p)
        core = next((list(range(m)) for m in range(3, M + 1)
                     if trivial_on(nullspace(system(X, sets[:m], zs[:m], k, p), m * k, p), list(range(m)), k, p) == 2 * k), None)
        assert core is not None
        cl = sorted(closure(sets, core, k))
        assert trivial_on(basis, cl, k, p) == 2 * k
        done += 1
    print(f"1  percolation rule: closure trivial in {done}/100 families")
    N, rho = 256, 0.25
    k = int(rho * N)
    for alpha, cap in ((0.50, 4), (0.40, 6), (0.30, 11)):
        a = int(alpha * N)
        need = []
        for _ in range(5):
            sets = [set(rnd.sample(range(N), a)) for _ in range(60)]
            need.append(next(m for m in range(2, 60) if len(closure(sets, range(m), k)) >= 54))
        assert max(need) <= cap < 2 * (1 - rho) / (alpha - rho) + 1e-9, (alpha, need)
        print(f"2  alpha = {alpha}: core needed {min(need)}..{max(need)}; Schubert count {2 * (1 - rho) / (alpha - rho):.1f}")
    print("PASS")
