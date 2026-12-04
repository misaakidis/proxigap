"""Round note §375: the pivot root budget and the tensor criterion (seconds).

Setting: RS[F_p, mu_n, k], rung a = 3M, x -> x^M fibres.  A pivot is a witness T at challenge gamma_0; a neighbour is a
witness T' at gamma != gamma_0 with loss set E = T \\ T'.  The direction checks of v on T, arranged by fold mode, form
S_T(j, h) = sum_{x in T} v(x) x^j (x^M)^h / V_T'(x), 0 <= j < M, h < 3.
Claims.
 (a) [P] Tensor criterion.  With R = sum_i e_i (x) K_{T_i}, e_i = (1, gamma_i), one pencil realises every (T_i, gamma_i)
     iff e_inf (x) K_{T_i} is not contained in R for every i (m <= p).  K_T = {x V_{T^c}(x) q(x) : deg q < a} and
     K_T meet K_T' = K_{T meet T'}.  Checked: containment <=> every pencil in R-perp has v fitting on T_i.
 (b) [P] Kernel law.  A neighbour losing points only in fibres b, c (partial fibres allowed) puts (bc, -(b+c), 1) in
     ker S_T.  Two realised label pairs force rank S_T = 1; then the pairs lie on one involution A + B(b+c) + C bc = 0.
 (c) [P] Root budget.  At rank one with t_0 t_2 != t_1^2, P_T(X) = sum_j w_j X^{M-1-j} vanishes at every point of the
     lost fibres that the neighbour keeps, so sum_i (2M - |E_i|) <= M - 1 over the pivot's matching.
 (d) [T] Sharpness at n = 64, M = 4, k = 32, p = 7681 (pivot = 11 full fibres): two pairs with total shortfall 0..3
     are realised (rank 1, kept points are roots of P_T); shortfall 4 kills the pivot (its vertical checks fall in R);
     three random disjoint pairs kill it, three full pairs on the reflection involution y y' = const do not.  Partial
     losses on three pairs are realised only for some gain choices: the budget is necessary, not sufficient.
 (e) [P] arithmetic.  Four-fibre list bound L <= M + 1 (Johnson count with RS overlap M - 1) and the gain budget give
     at most C(256, 4) (M + 1)(n - t) < 2^59 colours around one rank-one pivot at the prize.
Open: coverage (whether many colours must concentrate around few pivots); see §376.
"""
import math, random
import numpy as np

p = 7681; n = 64; k = 32; W = n - k; M = 4; L = n // M; a = 3 * M
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // n, p), n // 2, p) != 1); w = pow(g, (p - 1) // n, p)
X = [pow(w, i, p) for i in range(n)]
inv = lambda x: pow(int(x) % p, p - 2, p)
fibre = lambda l: [l + L * j for j in range(M)]
lab = lambda l: pow(X[l], M, p)
def rref(A):
    A = np.array(A, dtype=np.int64) % p; rk = 0; piv = []
    R, C = A.shape
    for c in range(C):
        if rk == R: break
        nz = np.nonzero(A[rk:, c])[0]
        if len(nz) == 0: continue
        r = rk + nz[0]; A[[rk, r]] = A[[r, rk]]
        A[rk] = A[rk] * inv(A[rk, c]) % p
        col = A[:, c].copy(); col[rk] = 0
        A = (A - np.outer(col, A[rk])) % p
        piv.append(c); rk += 1
    return A[:rk], piv

def rank(A):
    return 0 if len(A) == 0 else len(rref(A)[1])

def nullspace(A, ncols):
    if len(A) == 0: return [np.eye(ncols, dtype=np.int64)[i] for i in range(ncols)]
    Rr, piv = rref(A); out = []
    for f in [c for c in range(ncols) if c not in piv]:
        v = np.zeros(ncols, dtype=np.int64); v[f] = 1
        for i, c in enumerate(piv): v[c] = (-Rr[i, f]) % p
        out.append(v)
    return out

def checks(T, a):
    """K_T = {x V_{T^c}(x) x^i : i < a}, as vectors on mu_n."""
    Tc = [i for i in range(n) if i not in set(T)]
    base = []
    for x in X:
        v = x
        for t in Tc: v = v * (x - X[t]) % p
        base.append(v)
    return np.array([[b * pow(x, i, p) % p for b, x in zip(base, X)] for i in range(a)], dtype=np.int64)

def R_matrix(wits, a):
    rows = []
    for T, gm in wits:
        K = checks(T, a)
        rows.append(np.concatenate([K, K * gm % p], 1))
    return np.concatenate(rows, 0)

def fits(T, word, a):
    return not (checks(T, a) @ np.array(word, dtype=np.int64) % p).any()
def S_matrix(T, v):
    out = np.zeros((M, 3), dtype=np.int64)
    for x in T:
        d = 1
        for y in T:
            if y != x: d = d * (X[x] - X[y]) % p
        c = v[x] * inv(d) % p
        for j in range(M):
            for h in range(3):
                out[j, h] = (out[j, h] + c * pow(X[x], j + M * h, p)) % p
    return out

def trial(rng, keep, pairs=((0, 1), (2, 3)), gainpool=range(11, 16)):
    T = [i for l in range(11) for i in fibre(l)]
    wits = [(T, rng.randrange(p))]; info = []
    for (b, c), kp_ in zip(pairs, keep):
        F = fibre(b) + fibre(c); kept = rng.sample(F, kp_)
        E = [x for x in F if x not in kept]
        pool = [i for l in gainpool for i in fibre(l)]; G = rng.sample(pool, len(E))
        T2 = [x for x in T if x not in E] + G
        wits.append((T2, rng.randrange(p))); info.append((b, c, kept))
    R = R_matrix(wits, a)
    ns = nullspace(R, 2 * n)
    vec = sum(rng.randrange(p) * b for b in ns) % p
    u, v = list(vec[:n]), list(vec[n:])
    alive = all(not fits(Ti, v, a) for Ti, _ in wits)
    # tensor containment test for each witness
    rR = rank(R); contained = []
    for Ti, _ in wits:
        K = checks(Ti, a); E = np.concatenate([np.zeros_like(K), K], 1)
        contained.append(rank(np.concatenate([R, E], 0)) == rR)
    return T, u, v, alive, contained, info

def roots_ok(T, v, info):
    S = S_matrix(T, v); wv = S[:, np.nonzero(S.any(0))[0][0]]; t = S[np.nonzero(S.any(1))[0][0]]
    P = lambda x: sum(int(wv[j]) * pow(x, M - 1 - j, p) for j in range(M)) % p
    ker = all(not (S @ np.array([lab(b) * lab(c) % p, (-(lab(b) + lab(c))) % p, 1]) % p).any() for b, c, _ in info)
    nd = (int(t[0]) * int(t[2]) - int(t[1]) ** 2) % p != 0
    return rank(S), ker, nd, all(P(X[x]) == 0 for *_, kept in info for x in kept)


def criterion_check(rng, trials):
    agree = tot = 0
    for _ in range(trials):
        m = rng.randrange(2, 7); wits = [(rng.sample(range(n), k + a), rng.randrange(p)) for _ in range(m)]
        R = R_matrix(wits, a); ns = nullspace(R, 2 * n); rR = rank(R)
        for T, _ in wits:
            K = checks(T, a)
            cont = rank(np.concatenate([R, np.concatenate([np.zeros_like(K), K], 1)], 0)) == rR
            allfit = all(fits(T, list(b[n:]), a) for b in ns)
            agree += cont == allfit; tot += 1
    return agree, tot


if __name__ == "__main__":
    rng = random.Random(375)
    # (a) check spaces annihilate the code, and the criterion
    T = rng.sample(range(n), k + a); K = checks(T, a)
    code = np.array([[pow(x, j, p) for x in X] for j in range(k)], dtype=np.int64)
    assert not (K @ code.T % p).any() and rank(K) == a
    T2 = rng.sample(range(n), k + a); I = [x for x in T if x in T2]
    assert rank(np.concatenate([checks(T, a), checks(T2, a)], 0)) == 2 * a - max(0, len(I) - k)
    ag, tot = criterion_check(rng, 12); print(f"(a) criterion: {ag}/{tot} agree"); assert ag == tot and tot >= 30
    # (b)-(d)
    res = {}
    for keep in ((0, 0), (1, 1), (2, 1), (3, 0), (2, 2), (4, 0)):
        T, u, v, alive, cont, info = trial(rng, keep)
        res[keep] = (alive, cont[0]) + (roots_ok(T, v, info) if alive else ())
    for kk, vv in res.items(): print("(d) keep", kk, "->", vv)
    for kk in ((0, 0), (1, 1), (2, 1), (3, 0)): assert res[kk] == (True, False, 1, True, True, True)
    for kk in ((2, 2), (4, 0)): assert res[kk] == (False, True)
    _, _, _, al3, c3, _ = trial(rng, (0, 0, 0), pairs=((0, 1), (2, 3), (4, 5)))
    T, u, v, alr, cr, info = trial(rng, (0, 0, 0), pairs=((0, 10), (1, 9), (2, 8)))
    print("(d) three random pairs alive:", al3, " three reflection pairs alive:", alr, roots_ok(T, v, info))
    assert not al3 and c3[0] and alr and roots_ok(T, v, info) == (1, True, True, True)
    # (e) arithmetic
    for MM in (4, 64, 4096):
        Lmax = max(Lc for Lc in range(1, 3 * MM) if MM * Lc * Lc - 2 * MM * Lc <= Lc * (Lc - 1) * (MM - 1))
        assert Lmax == MM + 1
    N = 2 ** 20; t = N // 2 + 3 * 4096
    assert N - t == 512000 and math.log2(math.comb(256, 4) * 4097 * (N - t)) < 59
    print("(e) list bound M + 1 and pivot budget 2^%.2f" % math.log2(math.comb(256, 4) * 4097 * (N - t)))
    print("ok")
