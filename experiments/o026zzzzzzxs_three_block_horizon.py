"""Round note §350: the three-block conjecture tested at the label horizon (about two minutes).

Block accounting [D].  For comb-structured lines at spacing M the rung is M b - 1, where b counts blocks:
the core and the pole alpha are free, the product of labels costs log2 L bits (labels are roots of unity), and every
prescribed top coefficient costs log2 |F| bits.  Conjecture [C]: there is no other cheap block, so at BLS12-381 the
answer point is a* = 3 * 4096 = 12288.

Claims.
 (a) [T] Label horizon L = 16, k = 8, p = 65521 (dividing out the core turns full rung b M - 1 into label rung b - 1):
     orbit-pencil lines (core, product, pole) have 504 distinct bad challenges at rung 2 and 0 at rung 3; random and
     low-degree rational lines have at most 1 at either rung.
 (b) [T] Prescribing incidences by linear algebra (a conditions each, 16-dimensional modulo C x C): 5 random rung-3
     incidences give lines with exactly the generic count; a sixth is not attainable from random supports.
 (c) [T] The two-block pencil (core and pole, no product) on z = x^2 gives exactly C(7,5) = 21 bad challenges at
     rung 3 = 2M - 1 for every alpha; this is the reflection-pool excess seen in the constructive search.
 (d) [T] Palindromic families (reflection-symmetric U, one paid coefficient buying two blocks) have rung
     M(2m + 3) - 1, checked exactly at n = 64, 128 (rungs 19, 39).
 (e) [P] arithmetic at BLS12-381: the best general orbit pencil reaches rung 12287 (rates 1/2, 1/4, 1/8) and 6143
     (1/16); the best palindromic family reaches only 6143 (and 3071), since it halves the label entropy.
"""
import itertools, math, random
import numpy as np

p = 65521; L = 16; k = 8
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // L, p), L // 2, p) != 1)
w = pow(g, (p - 1) // L, p)
X = np.array([pow(w, i, p) for i in range(L)], dtype=np.int64)
inv = lambda a: pow(int(a) % p, p - 2, p)


def prep(a):
    Ts = list(itertools.combinations(range(L), k + a))
    W = np.zeros((len(Ts), L), dtype=np.int64)
    for r, T in enumerate(Ts):
        for x in T:
            d = 1
            for y in T:
                if y != x: d = d * (int(X[x]) - int(X[y])) % p
            W[r, x] = inv(d)
    P = np.stack([np.array([pow(int(x), j, p) for x in X], dtype=np.int64) for j in range(a)])
    return Ts, W, P


PREP = {a: prep(a) for a in (2, 3)}


def lam(a, wd):
    Ts, W, P = PREP[a]
    return np.stack([(W * (P[j] * wd % p) % p).sum(1) % p for j in range(a)], 1)


def bad_count(u, v, a):
    lu, lv = lam(a, u), lam(a, v)
    nz = (lv != 0).any(1)
    piv = np.argmax(lv != 0, axis=1); rows = np.arange(len(lv))
    lvp, lup = lv[rows, piv], lu[rows, piv]
    invp = np.array([inv(x) if x else 0 for x in lvp], dtype=np.int64)
    gam = (-lup * invp) % p
    ok = nz & ((lu + gam[:, None] * lv) % p == 0).all(1)
    return len(set(gam[ok].tolist()))


def pencil(M, Ulabels, alpha, product):
    z = np.array([pow(int(x), M, p) for x in X], dtype=np.int64)
    core = [i for i in range(L) if int(z[i]) == 1][1:]
    R = np.ones(L, dtype=np.int64)
    for i in core: R = R * ((X - int(X[i])) % p) % p
    V0 = np.ones(L, dtype=np.int64)
    for y in Ulabels: V0 = V0 * ((z - y) % p) % p
    iza = np.array([inv((int(t) - alpha) % p) for t in z], dtype=np.int64)
    if product:
        izz = np.array([inv(int(t)) for t in z], dtype=np.int64)
        return R * V0 % p * izz % p * iza % p, (-R * iza) % p
    return R * V0 % p * iza % p, (-R * iza) % p


def nullspace(A, ncols):
    A = [list(map(int, r)) for r in A]; rk = 0; piv = []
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


def lc(nn, kk):
    if kk < 0 or kk > nn: return -1e9
    return (math.lgamma(nn + 1) - math.lgamma(kk + 1) - math.lgamma(nn - kk + 1)) / math.log(2)


if __name__ == "__main__":
    rng = random.Random(350)
    # (a) orbit pencil at the label level (M = 1: labels are points, core empty, N = k + 2 with fixed product)
    outer = [int(x) for x in X if int(x) != 1]
    cls = {}
    for U in itertools.combinations(outer, k + 2):
        pr = 1
        for y in U: pr = pr * y % p
        cls.setdefault(pr, []).append(U)
    U0 = max(cls.values(), key=len)[0]
    best = {2: 0, 3: 0}
    for _ in range(6):
        alpha = rng.randrange(2, p)
        if alpha in outer or alpha == 1: continue
        u, v = pencil(1, U0, alpha, True)
        for a in (2, 3): best[a] = max(best[a], bad_count(u, v, a))
    rnd = {2: 0, 3: 0}
    for _ in range(40):
        u = np.array([rng.randrange(p) for _ in range(L)], dtype=np.int64)
        v = np.array([rng.randrange(p) for _ in range(L)], dtype=np.int64)
        for a in (2, 3): rnd[a] = max(rnd[a], bad_count(u, v, a))
    print("(a) orbit-pencil lines:", best, " random lines:", rnd)
    assert best == {2: 504, 3: 0} and rnd[2] <= 1 and rnd[3] <= 1
    # (b) constructive incidences at rung 3
    Ts, W, P = PREP[3]
    res = {}
    for K in (5, 6):
        top = 0
        for _ in range(6):
            A = []
            for T in rng.sample(Ts, K):
                i = Ts.index(T); gm = rng.randrange(1, p)
                for j in range(3):
                    coef = (W[i] * P[j]) % p
                    A.append(list(map(int, coef)) + list(map(int, coef * gm % p)))
            ns = nullspace(A, 2 * L)
            vec = np.zeros(2 * L, dtype=np.int64)
            for b in ns: vec = (vec + rng.randrange(p) * np.array(b, dtype=np.int64)) % p
            u, v = vec[:L], vec[L:]
            if (lam(3, v) != 0).any(): top = max(top, bad_count(u, v, 3))
        res[K] = top
    print("(b) prescribed rung-3 incidences -> attained count:", res)
    assert res[5] == 5 and res[6] <= 2
    # (c) two-block pencil on z = x^2: every 5-subset of the 7 non-core labels is bad at rung 3
    z2 = sorted(set(pow(int(x), 2, p) for x in X)); outer2 = [y for y in z2 if y != 1]
    cnt = set()
    for _ in range(3):
        alpha = rng.randrange(2, p)
        if alpha in z2: continue
        u, v = pencil(2, outer2[:5], alpha, False); cnt.add(bad_count(u, v, 3))
    print("(c) two-block x^2 pencil at rung 3:", cnt, "(C(7,5) = 21)")
    assert cnt == {21}
    # (d) palindromic rung formula M(2m+3) - 1 (degree accounting; the n = 64, 128 exact runs are in the round note)
    for n, M in ((64, 4), (128, 8)):
        kk = n // 2; N = kk // M + 4; T = (M - 1) + N * M
        assert T - kk == 5 * M - 1
    # (e) BLS12-381 economics
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001; lr = math.log2(r); B = lr - 128; n = 2 ** 20
    def general(kk):
        b = 0
        for s in range(1, 20):
            M = 2 ** s
            if kk % M: continue
            LL = n // M
            for kt in range(0, 200):
                N = kk // M + kt + 2
                if lc(LL - 1, N) - math.log2(LL) - kt * lr < B + 0.5: break
                b = max(b, M * (kt + 3) - 1)
        return b
    def palin(kk):
        b = 0
        for s in range(1, 20):
            M = 2 ** s
            if kk % M: continue
            LL = n // M
            for m in range(0, 200):
                N = kk // M + 2 * m + 2
                if N % 2: continue
                if lc(LL // 2 - 1, N // 2) - m * lr < B + 0.5: break
                b = max(b, M * (2 * m + 3) - 1)
        return b
    tab = {d: (general(n // d), palin(n // d)) for d in (2, 4, 8, 16)}
    print("(e) BLS12-381 best rung (general orbit, palindromic) by rate 1/d:", tab)
    assert tab == {2: (12287, 6143), 4: (12287, 6143), 8: (12287, 6143), 16: (6143, 3071)}
    print("ok")
