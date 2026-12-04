"""Round note §376: the tensor criterion as a Hankel pencil; the attack is a flat Kronecker pencil (about ten seconds).

A line (u, v) on RS[F_p, mu_n, k], W = n - k, rung a, t = W - a.  Moments m_j(w) = sum_x w(x) x^{1+j}, j < W, and the
a x (t+1) Hankel matrices H_w[i][l] = m_{i+l}(w).
Claims.
 (a) [P] Hankel form of the tensor criterion.  K_T = {x V_E(x) q(x) : deg q < a}, E = T^c, so (T, gamma) is a witness
     iff the locator Lambda_E (degree t) lies in ker H(gamma), H(gamma) = H_u + gamma H_v, and H_v Lambda_E != 0.
     Checked against direct interpolation.
 (b) [P] Kronecker reduction.  Let P_1..P_s (s = t + 1 - rho, rho = rank over F(gamma)) be a minimal polynomial basis of
     ker H(gamma) with degrees eps_i, D = sum eps_i, V_0 = common kernel (the eps = 0 part), Pi = span of all their
     coefficient vectors (dim s + D).  Outside the eigenvalues of the regular part (at most a - D of them when H has
     full row rank) ker H(gamma) = span P_i(gamma), so every witness locator lies in Pi \\ V_0, and a locator outside
     V_0 lies in at most one ker H(gamma): it determines its colour.
 (c) [P] Flat case D = 1: ker H(gamma) = V_0 + <A + gamma B>; every split locator in Pi off V_0 + <B> is a witness, of
     colour gamma = y/x for Lambda = v_0 + x A + y B.  Colours = distinct ratios of split locators in a linear space.
 (d) [T] n = 16, k = 8, p = 65521, rung 2: random lines have indices {0:3, 1:2} (D = a, Pi = everything) and no
     colours; lines with 3, 5, 7 prescribed incidences stay curved (D = a; 3, 5, 8 colours); the orbit pencil has
     {0:4, 1:1}, D = 1, Pi of codimension 1 cut out by Lambda_0 = c Lambda_t (the group law as one linear
     condition); all 504 split locators in Pi \\ V_0 are bad supports, with 502 distinct colours, and they are all
     the bad supports.
 (e) [T] n = 64, M = 4, k = 32, p = 7681, rung 11: random lines {1:11}; the orbit pencil {0:10, 1:1}, Pi of
     codimension 10 = rho - D, and each of its bad supports has its locator in Pi \\ V_0 with the matching colour.
     The 189 witness locators (x - x_0) Q(x^M) with fixed product span only 5 dimensions of Pi.
Conjecture [C] (scroll form of (G2)): the bad locators of a line are the split locators on its Kronecker scroll, of
codimension D - 1 in the flat Pi; curvature never helps:
colours <= (a + 2W) + n^{O(1)} r^{-(D-1)} #split(Pi \\ V_0).
"""
import itertools, functools, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def make(p, n):
    g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1); w = pow(g, (p - 1) // n, p)
    return [pow(w, i, p) for i in range(n)]


def rankp(A, p):
    A = [list(map(int, r)) for r in A]; rk = 0
    for c in range(len(A[0]) if A else 0):
        pv = next((i for i in range(rk, len(A)) if A[i][c] % p), None)
        if pv is None: continue
        A[rk], A[pv] = A[pv], A[rk]; iv = pow(A[rk][c], p - 2, p); A[rk] = [x * iv % p for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] % p:
                f = A[i][c]; A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rk])]
        rk += 1
    return rk


def nullsp(A, ncols, p):
    A = [list(map(int, r)) for r in A]; rk = 0; piv = []
    for c in range(ncols):
        pv = next((i for i in range(rk, len(A)) if A[i][c] % p), None)
        if pv is None: continue
        A[rk], A[pv] = A[pv], A[rk]; iv = pow(A[rk][c], p - 2, p); A[rk] = [x * iv % p for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] % p:
                f = A[i][c]; A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rk])]
        piv.append(c); rk += 1
    out = []
    for f in [c for c in range(ncols) if c not in piv]:
        v = [0] * ncols; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-A[i][f]) % p
        out.append(v)
    return out


class Line:
    def __init__(self, X, p, k, a, u, v):
        self.X, self.p, self.a = X, p, a; n = len(X); W = n - k; self.t = t = W - a
        mom = lambda w: [sum(int(w[i]) * pow(X[i], 1 + j, p) for i in range(n)) % p for j in range(W)]
        hk = lambda m: [[m[i + l] for l in range(t + 1)] for i in range(a)]
        self.Hu, self.Hv = hk(mom(u)), hk(mom(v))

    def block(self, d):
        a, t = self.a, self.t
        B = [[0] * ((t + 1) * (d + 1)) for _ in range(a * (d + 2))]
        for e in range(d + 1):
            for i in range(a):
                for l in range(t + 1):
                    B[a * e + i][(t + 1) * e + l] = self.Hu[i][l]; B[a * (e + 1) + i][(t + 1) * e + l] = self.Hv[i][l]
        return B

    def kronecker(self, dmax=3):
        N = [(self.t + 1) * (d + 1) - rankp(self.block(d), self.p) for d in range(dmax + 1)]
        eps = {}
        for e in range(dmax + 1):
            c = N[e] - 2 * (N[e - 1] if e else 0) + (N[e - 2] if e > 1 else 0)
            if c: eps[e] = c
        return eps

    def spaces(self, d=2):
        t = self.t; ns = nullsp(self.block(d), (t + 1) * d + t + 1, self.p)
        Pi = [b[(t + 1) * e:(t + 1) * (e + 1)] for b in ns for e in range(d + 1)]
        return Pi, nullsp(self.Hu + self.Hv, t + 1, self.p)

    def colour(self, lam):
        p = self.p
        hu = [sum(r[l] * lam[l] for l in range(self.t + 1)) % p for r in self.Hu]
        hv = [sum(r[l] * lam[l] for l in range(self.t + 1)) % p for r in self.Hv]
        if not any(hv): return None
        j = next(i for i in range(self.a) if hv[i]); gm = (-hu[j] * pow(hv[j], p - 2, p)) % p
        return gm if all((x + gm * y) % p == 0 for x, y in zip(hu, hv)) else None


def locator(E, X, p):
    c = [1]
    for i in E: c = [((c[j - 1] if j else 0) - X[i] * (c[j] if j < len(c) else 0)) % p for j in range(len(c) + 1)]
    return c


def part16(rng):
    import o026zzzzzzxs_three_block_horizon as H
    p, L, k = H.p, H.L, H.k; X = [int(x) for x in H.X]; a = 2
    out = {}
    # (a) Hankel form vs direct, on random lines and supports
    agree = tot = 0
    for _ in range(4):
        u = [rng.randrange(p) for _ in range(L)]; v = [rng.randrange(p) for _ in range(L)]
        ln = Line(X, p, k, a, u, v); lu, lv = H.lam(a, np.array(u)), H.lam(a, np.array(v))
        Ts = H.PREP[a][0]
        for r in rng.sample(range(len(Ts)), 40):
            E = [i for i in range(L) if i not in Ts[r]]; lamE = locator(E, X, p)
            hu = [sum(rr[l] * lamE[l] for l in range(ln.t + 1)) % p for rr in ln.Hu]
            hv = [sum(rr[l] * lamE[l] for l in range(ln.t + 1)) % p for rr in ln.Hv]
            # direct: Lagrange dual functionals; zero sets must coincide (both are bases of K_T)
            agree += ((not any(hu)) == (not lu[r].any())) and ((not any(hv)) == (not lv[r].any())); tot += 1
    out["hankel"] = (agree, tot)
    rnd = [Line(X, p, k, a, [rng.randrange(p) for _ in range(L)], [rng.randrange(p) for _ in range(L)]).kronecker()
           for _ in range(2)]
    pres = []
    Ts, Wt, P = H.PREP[a]
    for K in (3, 5, 7):
        A = []
        for T in rng.sample(Ts, K):
            i = Ts.index(T); gm = rng.randrange(1, p)
            for j in range(a):
                coef = (Wt[i] * P[j]) % p; A.append(list(map(int, coef)) + list(map(int, coef * gm % p)))
        vec = np.zeros(2 * L, dtype=np.int64)
        for b in H.nullspace(A, 2 * L): vec = (vec + rng.randrange(p) * np.array(b, dtype=np.int64)) % p
        u, v = vec[:L], vec[L:]
        pres.append((K, H.bad_count(u, v, a), Line(X, p, k, a, list(u), list(v)).kronecker()))
    outer = [x for x in X if x != 1]; cls = {}
    for U in itertools.combinations(outer, k + 2):
        cls.setdefault(functools.reduce(lambda s, y: s * y % p, U, 1), []).append(U)
    U0 = max(cls.values(), key=len)[0]
    u, v = H.pencil(1, U0, 12345, True); u, v = list(map(int, u)), list(map(int, v))
    ln = Line(X, p, k, a, u, v); Pi, V0 = ln.spaces(); dPi = rankp(Pi, p)
    bad_split = set(); cols = set(); inV0 = 0
    for E in itertools.combinations(range(L), ln.t):
        lam = locator(E, X, p)
        if rankp(Pi + [lam], p) == dPi:
            if rankp(V0 + [lam], p) == len(V0): inV0 += 1; continue
            gm = ln.colour(lam)
            if gm is not None: bad_split.add(E); cols.add(gm)
    lu, lv = H.lam(a, np.array(u)), H.lam(a, np.array(v))
    direct = set()
    for r, T in enumerate(Ts):
        if lv[r].any():
            j = int(np.argmax(lv[r] != 0)); gm = (-int(lu[r, j]) * pow(int(lv[r, j]), p - 2, p)) % p
            if not ((lu[r] + gm * lv[r]) % p).any(): direct.add(tuple(i for i in range(L) if i not in T))
    E0 = next(iter(bad_split)); lam0 = locator(E0, X, p); c = lam0[0]
    glaw = all((x[0] - c * x[ln.t]) % p == 0 for x in Pi)
    out.update(rnd=rnd, pres=pres, orbit=(ln.kronecker(), dPi, len(V0), len(bad_split), len(cols), inV0,
                                          bad_split == direct, glaw))
    return out


def part64(rng):
    p, n, k, M, a = 7681, 64, 32, 4, 11; X = make(p, n); L = n // M; kp = k // M
    z = [pow(x, M, p) for x in X]; fib = {}
    for i, zz in enumerate(z): fib.setdefault(zz, []).append(i)
    labels = sorted(fib); core = fib[1][1:]; outer = [y for y in labels if y != 1]
    Rc = lambda x: functools.reduce(lambda s, b: s * b % p, [(x - X[t]) % p for t in core], 1)
    V = lambda U, x: functools.reduce(lambda s, b: s * b % p, [(x - y) % p for y in U], 1)
    cls = {}
    for U in itertools.combinations(outer, kp + 2):
        cls.setdefault(functools.reduce(lambda s, y: s * y % p, U, 1), []).append(U)
    U0 = max(cls.values(), key=len)[0]
    while True:
        alpha = rng.randrange(2, p)
        if alpha not in fib: break
    f2 = [(-Rc(x) * pow(zz - alpha, p - 2, p)) % p for x, zz in zip(X, z)]
    f1 = [Rc(x) * V(U0, zz) % p * pow(zz * (zz - alpha) % p, p - 2, p) % p for x, zz in zip(X, z)]
    rnd = Line(X, p, k, a, [rng.randrange(p) for _ in range(n)], [rng.randrange(p) for _ in range(n)]).kronecker()
    ln = Line(X, p, k, a, f1, f2); eps = ln.kronecker(); Pi, V0 = ln.spaces(); dPi = rankp(Pi, p)
    ok = bad = 0; cols = set()
    for U in itertools.combinations(outer, kp + 2):
        T = set(core + [i for y in U for i in fib[y]]); E = [i for i in range(n) if i not in T]
        lam = locator(E, X, p); gm = ln.colour(lam)
        if gm is None: continue
        bad += 1; cols.add(gm)
        ok += rankp(Pi + [lam], p) == dPi and rankp(V0 + [lam], p) > len(V0)
    return rnd, eps, dPi, len(V0), ln.t + 1, bad, ok, len(cols)


if __name__ == "__main__":
    rng = random.Random(376)
    o = part16(rng)
    print("(a) Hankel form vs direct:", o["hankel"]); assert o["hankel"][0] == o["hankel"][1] == 160
    print("(d) random:", o["rnd"], " prescribed (K, colours, indices):", o["pres"])
    assert all(e == {0: 3, 1: 2} for e in o["rnd"])
    assert all(K <= c <= K + 2 and e == {0: 3, 1: 2} for K, c, e in o["pres"])
    eps, dPi, dV0, nbad, ncol, inV0, same, glaw = o["orbit"]
    print(f"(d) orbit: indices {eps}, dim Pi {dPi}, dim V0 {dV0}, bad split locators in Pi\\V0 {nbad}, colours {ncol},"
          f" split in V0 {inV0}, equals direct bad set {same}, Pi = group-law hyperplane {glaw}")
    assert eps == {0: 4, 1: 1} and (dPi, dV0, nbad, ncol, inV0) == (6, 4, 504, 502, 0) and same and glaw
    rnd, eps, dPi, dV0, tt, bad, ok, ncol = part64(rng)
    print(f"(e) n=64 random {rnd}; orbit {eps}, dim Pi {dPi} of {tt}, dim V0 {dV0}; bad supports {bad}, colours {ncol},"
          f" locators in Pi\\V0 {ok}")
    assert rnd == {1: 11} and eps == {0: 10, 1: 1} and (dPi, dV0, tt) == (12, 10, 22) and ok == bad >= 150
    print("ok")
