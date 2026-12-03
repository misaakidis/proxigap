"""Round note §351: the pole-aware heard-rows lemma for orbit-type lines (about three minutes).

Label level: RS[mu_L, k'], rung b', |U| = N = k' + b', dual functionals D_j(U, F) = sum_{y in U} F(y) y^j / V_U'(y).
Claims.
 (a) [P] Residue formula: F = 1/(Y - beta) (beta off mu_L) gives D_j = -beta^j / V_U(beta); F = 1/Y gives
     D_j = -[j = 0]/V_U(0); F = Y^m gives D_j = h_{m + j - N + 1}(U).  Checked exactly (90 cases).
 (b) [P] Pricing lemma.  Let u, v have simple poles in P + {0} (P off the tower) and polynomial parts of degree
     <= k'.  Then D(U, w) = -W diag(x(U)) c^w + g^w e_{b'-1}, W = (beta^j) Vandermonde, x_beta(U) = 1/V_U(beta).
     (i) If |P| + 1 < b', a line has at most one distinct bad challenge at rung b' (recurrence of order |P| + 1
     annihilates W s, so g^u + gamma g^v = 0 and s = 0).  (ii) If |P| + 1 >= b', the pole values of bad U lie in
     the image of a map from (gamma, ker W), of dimension |P| + 2 - b': within a product class they satisfy at least
     b' - 2 field-valued conditions.
 (c) [P] Full-level reduction: for u = R(x) F1(x^M), v = R(x) F2(x^M) with R the locator of M - 1 core points of
     the fibre z = 1, a support core + fibres(U) is bad at full rung M(b' + 1) - 1 iff U is bad at label rung b'.
     Hence an orbit-type family bad at full rung a pays at least ceil((a + 1)/M) - 3 field-valued conditions.
 (d) [T] Constructive check at L = 16, k' = 8, b' = 3, p = 65521: with P = {alpha} no line in the class has two
     distinct challenges; with P = {alpha_1, alpha_2} two incidences are attainable and give exactly 2 challenges,
     three are not attainable.
Not covered: higher-order poles and polynomial parts beyond degree k' (the invariants h_s, derivative sums; the
invariant-linear form (b) still holds, the dimension count is open), polyphase rank > 1 (§312 heard rows), and the
counting step (how many torsion U have pole values on a given set of codimension b' - 2).
"""
import itertools, random
import numpy as np

p = 65521; L = 16; kp = 8
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // L, p), L // 2, p) != 1)
w = pow(g, (p - 1) // L, p)
mu = [pow(w, i, p) for i in range(L)]
inv = lambda a: pow(a % p, p - 2, p)


def D(U, F, bp):
    out = []
    for j in range(bp):
        s = 0
        for y in U:
            d = 1
            for z in U:
                if z != y: d = d * (y - z) % p
            s = (s + F(y) * pow(y, j, p) * inv(d)) % p
        out.append(s)
    return out


def VU(U, x):
    r = 1
    for y in U: r = r * (x - y) % p
    return r


def h(U, s):
    if s < 0: return 0
    tot = 0
    for c in itertools.combinations_with_replacement(U, s):
        t = 1
        for y in c: t = t * y % p
        tot = (tot + t) % p
    return tot if s > 0 else 1


def offtower(rng):
    while True:
        t = rng.randrange(2, p)
        if t not in mu: return t


def nullspace(A, ncols):
    A = [list(r) for r in A]; rk = 0; piv = []
    for c in range(ncols):
        pv = next((i for i in range(rk, len(A)) if A[i][c] % p), None)
        if pv is None: continue
        A[rk], A[pv] = A[pv], A[rk]; iv = inv(A[rk][c]); A[rk] = [x * iv % p for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] % p:
                f = A[i][c]; A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rk])]
        piv.append(c); rk += 1
    basis = []
    for f in [c for c in range(ncols) if c not in piv]:
        vec = [0] * ncols; vec[f] = 1
        for i, c in enumerate(piv): vec[c] = (-A[i][f]) % p
        basis.append(vec)
    return basis


# exact bad-challenge counter at rung b over all |T| = k' + b subsets
def make_counter(b):
    Ts = list(itertools.combinations(range(L), kp + b))
    Wt = np.zeros((len(Ts), L), dtype=np.int64)
    for r, T in enumerate(Ts):
        for x in T:
            d = 1
            for y in T:
                if y != x: d = d * (mu[x] - mu[y]) % p
            Wt[r, x] = inv(d)
    P = np.stack([np.array([pow(x, j, p) for x in mu], dtype=np.int64) for j in range(b)])
    def lam(wd): return np.stack([(Wt * (P[j] * wd % p) % p).sum(1) % p for j in range(b)], 1)
    def count(u, v):
        lu, lv = lam(u), lam(v)
        nz = (lv != 0).any(1); piv = np.argmax(lv != 0, axis=1); rows = np.arange(len(lv))
        invp = np.array([inv(int(x)) if x else 0 for x in lv[rows, piv]], dtype=np.int64)
        gam = (-lu[rows, piv] * invp) % p
        ok = nz & ((lu + gam[:, None] * lv) % p == 0).all(1)
        return len(set(gam[ok].tolist())), lam
    return count


if __name__ == "__main__":
    rng = random.Random(351)
    # (a) residue formula
    bad = tests = 0
    for bp in (2, 3, 4):
        N = kp + bp
        for _ in range(5):
            U = rng.sample(mu, N); beta = offtower(rng)
            bad += D(U, lambda y: inv(y - beta), bp) != [(-pow(beta, j, p) * inv(VU(U, beta))) % p for j in range(bp)]
            bad += D(U, lambda y: inv(y), bp) != [(-inv(VU(U, 0))) % p if j == 0 else 0 for j in range(bp)]
            tests += 2
            for m in (kp - 1, kp, kp + 1, kp + 2):
                bad += D(U, lambda y: pow(y, m, p), bp) != [h(U, m + j - N + 1) for j in range(bp)]; tests += 1
    print(f"(a) residue formula: {tests} checks, {bad} failures"); assert bad == 0 and tests == 90
    # (c) degree bookkeeping of the full-level reduction
    for n, M in ((64, 4), (256, 16), (2 ** 20, 4096)):
        k = n // 2
        for bprime in (1, 2, 3):
            N = k // M + bprime
            assert (M - 1) + N * M - k == M * (bprime + 1) - 1
            assert (M - 1) + M * (k // M - 1) == k - 1
    # (d) constructive pricing check at rung 3
    b = 3; N = kp + b
    count = make_counter(b)
    cls = {}
    for U in itertools.combinations(mu, N):
        pr = 1
        for y in U: pr = pr * y % p
        cls.setdefault(pr, []).append(U)
    big = max(cls.values(), key=len)
    results = {}
    for q in (1, 2):
        al = [offtower(rng) for _ in range(q)]
        phis = [lambda y: inv(y)] + [(lambda a_: (lambda y: inv(y - a_)))(a_) for a_ in al] + [lambda y: pow(y, kp, p)]
        m = len(phis)
        for K in (1, 2, 3):
            best = 0; sols = 0
            for _ in range(4):
                inc = [(U, rng.randrange(1, p)) for U in rng.sample(big, K)]
                A = []
                for U, gm in inc:
                    Dp = [D(U, f, b) for f in phis]
                    for j in range(b): A.append([Dp[i][j] for i in range(m)] + [gm * Dp[i][j] % p for i in range(m)])
                ns = nullspace(A, 2 * m)
                for _ in range(2):
                    if not ns: break
                    cvec = [0] * (2 * m)
                    for bv in ns:
                        r = rng.randrange(p); cvec = [(x + r * y) % p for x, y in zip(cvec, bv)]
                    u = np.array([sum(cvec[i] * phis[i](x) for i in range(m)) % p for x in mu], dtype=np.int64)
                    v = np.array([sum(cvec[m + i] * phis[i](x) for i in range(m)) % p for x in mu], dtype=np.int64)
                    c, lam = count(u, v)
                    if not (lam(v) != 0).any(): continue
                    sols += 1; best = max(best, c)
            results[(q, K)] = (sols, best)
    print("(d) (|P|, prescribed) -> (nondegenerate lines, max distinct challenges):", results)
    assert results[(1, 1)][1] == 1 and results[(1, 2)][1] <= 1 and results[(1, 3)][1] <= 1
    assert results[(2, 2)][1] == 2 and results[(2, 3)][1] <= 1
    print("ok")
