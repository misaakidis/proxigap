#!/usr/bin/env python3
"""cA04 -- the window Newton identity, the flip operator, and the descent theorem in one line (section CA9 of
notes/CONJECTURE_A_SYMBOLIC_20261021.md).  Runtime about 35 s (gcc needed for the helper cA04_z4count.c).

Notation: N = 2^K, M = N/2, A = F_2[Z/M] = Z[zeta_N]/2 = F_2[w]/w^M with g = 1 + w the image of zeta; D_{a,b} = e_a e_b - e_{a-1}e_{b+1}
= [y^a z^{b+1}](z - y)E(y)E(z); a fold F has singles S1 and doubles; s = p_1(S1) = sum_{r in S1} g^r; Dbar = D mod 2.

Claims asserted:

 (1) [P] Window Newton identity, exact in Z[zeta_N]:  (j+j') D_{j,j'} = sum_{m>=1} (-1)^{m-1} p_m(T) (D_{j-m,j'} + D_{j,j'-m}).
     Checked on every window of random t-sets at N = 16 and N = 32.  Mod 2 it gives Dbar in the ideal (s) for every odd window.
 (2) [P] Flip derivative: replacing a single x of T by -x changes D_{j,j'} by 2x W_{j,j'}(T minus x) mod 4, where
     W_{j,j'} = e_{j-2}e_{j'+1} - e_j e_{j'-1}.  So the sign-layer map of CA5(b) is l_F(b) = sum_{r in B} g^r Wbar(F minus r),
     and Dbar(F) = l_F(s).  Checked exactly mod 4 at N = 16, 32.
 (3) [P] The two parities of CA6 are one.  With C0(u) = [y^j z^{j'+1}](y+z)^2 (1+y)^t (1+z)^t u/((1+uy)(1+uz)) in F_2[u]:
     kappa_1 = C0(1), kappa_2 = C0'(1), and kappa_1 = kappa_2 for every even t and odd window.  Checked for all even t < 160.
 (4) [P] Descent in one line: if kappa = 1, l_F is injective on all of A for every fold F, hence Dbar(F) = l_F(s) != 0
     unless S1 is empty, and v_w(Dbar(F)) = v_w(s).  Checked: rank l_F = M on random folds for every kappa = 1 window at N = 32
     and on a sample of windows at N = 64; v_w(Dbar) >= v_w(s) always, with equality iff kappa = 1, on random folds at N = 32.
 (5) [P] formula, [T] numbers.  Exact mod-4 count:  |Z_4(D)| = C(M, t/2) + sum over folds F with S1 nonempty and l_F(s) = 0 of
     [tau_F in l_F(V_S1)] 2^{dim ker(l_F | V_S1)}.  At N = 16 it equals the brute-force mod-4 count on all 12 odd windows; at
     N = 32 it reproduces the nine mod-4 counts of CA5(c) (e_7: 904 400, e_3: 28 048, D_{2,9}: 568 272, D_{5,8}: 23 056, ...).
 (7) [T] Generic kernels (CA9(f)): for the kappa = 0 windows, dim ker l0 (l0(g^r) = C0(g^r)) has least value 2 log2 M - 1 on 8 of 24,
     32 of 112, 128 of 480 windows at N = 32, 64, 128 (e_3, D_{3,6}, D_{4,7} at N = 32) and largest value 12, 26, 54; e_7 at N = 32 has 12.
 (6) [X] of the header clause "max|F| ~ C(N/2, t/2)": e_7 at N = 32 vanishes on every set (mu_8-coset) u (6 further points),
     a family of 4 C(24,6) = 538 384 sets, 47 times C(16,7).

The prize is not proved.
"""
import itertools
import os
import random
import subprocess
import sys
import tempfile
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cA02_char2_descent import zmul, evec, wcoeffs, rot  # noqa: E402


def zadd(a, b):
    return [u + v for u, v in zip(a, b)]


def mono(e, N):
    h = N // 2
    x = [0] * h
    e %= N
    x[e % h] = 1 if e < h else -1
    return x


def win(P, a, b, h):
    g = lambda k: P[k] if 0 <= k < len(P) else [0] * h
    return [u - v for u, v in zip(zmul(g(a), g(b), h), zmul(g(a - 1), g(b + 1), h))]


def psum(T, m, N):
    r = [0] * (N // 2)
    for e in T:
        r = zadd(r, mono(e * m, N))
    return r


def odd_windows(t):
    return [(j, jp) for j in range(0, t + 2) for jp in range(j, t + 1) if (j + jp) % 2]


def check_newton_and_flip():
    random.seed(3)
    for N, reps in ((16, 30), (32, 12)):
        h, t = N // 2, N // 2 - 2
        n = 0
        for _ in range(reps):
            T = random.sample(range(N), t)
            P = evec(T, N, t)
            for j in range(0, t + 2):
                for jp in range(j, t + 1):
                    lhs = [(j + jp) * c for c in win(P, j, jp, h)]
                    rhs = [0] * h
                    for m in range(1, j + jp + 2):
                        term = zadd(win(P, j - m, jp, h), win(P, j, jp - m, h))
                        rhs = zadd(rhs, [(-1) ** (m - 1) * c for c in zmul(psum(T, m, N), term, h)])
                    assert lhs == rhs, (N, T, j, jp)
                    x = random.choice(T)
                    if (x + h) % N in T:
                        continue
                    T2 = [e if e != x else (e + h) % N for e in T]
                    diff = [u - v for u, v in zip(win(evec(T2, N, t), j, jp, h), win(P, j, jp, h))]
                    f = evec([e for e in T if e != x], N, t)
                    g = lambda k: f[k] if 0 <= k < len(f) else [0] * h
                    W = [u - v for u, v in zip(zmul(g(j - 2), g(jp + 1), h), zmul(g(j), g(jp - 1), h))]
                    pred = [2 * c for c in zmul(mono(x, N), W, h)]
                    assert all((u - v) % 4 == 0 for u, v in zip(diff, pred)), (N, j, jp)
                    n += 1
        print("(1)(2) N = %d: window Newton identity exact and flip derivative mod 4 on %d (set, window) pairs" % (N, n))


def b2(n, k):
    return 1 if 0 <= k <= n and (k & ~n) == 0 else 0


def C0_poly(t, j, jp):
    """coefficients of C0(u) mod 2, as a dict m -> bit:  C0(u) = sum_{a,b} u^{1+a+b} [C(t,j-2-a)C(t,j'+1-b) + C(t,j-a)C(t,j'-1-b)]"""
    c = {}
    for a in range(0, j + 1):
        for b_ in range(0, jp + 2):
            v = (b2(t, j - 2 - a) & b2(t, jp + 1 - b_)) ^ (b2(t, j - a) & b2(t, jp - 1 - b_))
            if v:
                c[1 + a + b_] = c.get(1 + a + b_, 0) ^ 1
    return c


def check_kappas():
    n = 0
    for t in range(2, 160, 2):
        for j, jp in odd_windows(t):
            k1 = (b2(t - 1, j - 2) & b2(t - 1, jp + 1)) ^ (b2(t - 1, j) & b2(t - 1, jp - 1))
            k2 = ((b2(t - 2, j - 2) & b2(t - 2, jp + 1)) ^ (b2(t - 2, j) & b2(t - 2, jp - 1))
                  ^ (b2(t - 2, j - 3) & b2(t - 2, jp)) ^ (b2(t - 2, j - 1) & b2(t - 2, jp - 2)))
            assert k1 == k2, (t, j, jp)
            if t <= 40:
                c = C0_poly(t, j, jp)
                val = sum(c.values()) % 2                                 # C0(1)
                der = sum(v for m, v in c.items() if m % 2) % 2           # C0'(1) in characteristic 2
                assert val == k1 and der == k2, (t, j, jp)
            n += 1
    print("(3) kappa_1 = kappa_2 on all %d odd windows with t even < 160; = C0(1) and C0'(1) for t <= 40" % n)


# ---------------- F_2[Z/M] helpers ----------------
def mulA(a, b, M):
    r = 0
    while b:
        i = (b & -b).bit_length() - 1
        r ^= rot(a, i, M)
        b &= b - 1
    return r


def ebars(fold, M, t):
    E = [1] + [0] * (t + 1)
    for r, m in enumerate(fold):
        for _ in range(m):
            for k in range(t + 1, 0, -1):
                E[k] ^= rot(E[k - 1], r, M)
    return E


def rankF2(vecs):
    vecs = [v for v in vecs]
    r = 0
    for bit in range(64):
        p = next((i for i in range(r, len(vecs)) if (vecs[i] >> bit) & 1), None)
        if p is None:
            continue
        vecs[r], vecs[p] = vecs[p], vecs[r]
        for i in range(len(vecs)):
            if i != r and (vecs[i] >> bit) & 1:
                vecs[i] ^= vecs[r]
        r += 1
    return r


def wval(x, M):
    c = wcoeffs(x, M)
    return M if c == 0 else (c & -c).bit_length() - 1


def random_fold(M, t, rng):
    while True:
        d = 2 * rng.randint(1, t // 2)
        if d + (t - d) // 2 <= M:
            break
    cls = rng.sample(range(M), d + (t - d) // 2)
    fold = [0] * M
    for r in cls[:d]:
        fold[r] = 1
    for r in cls[d:]:
        fold[r] = 2
    return fold


def check_injectivity():
    rng = random.Random(11)
    for M, nfold, wsample in ((16, 40, None), (32, 6, 24)):
        t = M - 2
        wins = odd_windows(t)
        crit = [w for w in wins if C0_poly(t, *w) and sum(C0_poly(t, *w).values()) % 2]
        if wsample:
            crit = rng.sample(crit, wsample)
        for _ in range(nfold):
            fold = random_fold(M, t, rng)
            E = ebars(fold, M, t)
            G = lambda k: E[k] if 0 <= k <= t else 0
            Dw = {}
            def Dbar(a, b):
                if (a, b) not in Dw:
                    Dw[(a, b)] = mulA(G(a - 1), G(b + 1), M) ^ mulA(G(a), G(b), M)
                return Dw[(a, b)]
            for j, jp in crit:
                Cm = [0] + [Dbar(j - m, jp) ^ Dbar(j, jp - m) for m in range(1, j + jp + 3)]
                cols = []
                for r in range(M):
                    v = 0
                    for m in range(1, len(Cm)):
                        if Cm[m]:
                            v ^= mulA(Cm[m], rot(1, (m * r) % M, M), M)
                    cols.append(v)
                assert rankF2(cols) == M, (M, j, jp, fold)
        print("(4) N = %d: l_F has rank M = %d on all of A for %d kappa = 1 windows x %d random folds" % (2 * M, M, len(crit), nfold))
    # valuation statement on N = 32
    M, t = 16, 14
    wins = odd_windows(t)
    for _ in range(150):
        fold = random_fold(M, t, rng)
        E = ebars(fold, M, t)
        G = lambda k: E[k] if 0 <= k <= t else 0
        s = sum(1 << r for r in range(M) if fold[r] == 1)
        vs = wval(s, M)
        for j, jp in wins:
            D = mulA(G(j - 1), G(jp + 1), M) ^ mulA(G(j), G(jp), M)
            vD = wval(D, M)
            kap = sum(C0_poly(t, j, jp).values()) % 2
            assert vD >= vs and ((vD == vs) == bool(kap)), (fold, j, jp, vD, vs)
    print("(4) N = 32: v_w(Dbar) >= v_w(s) on 150 random folds x 56 odd windows, equality exactly on the kappa = 1 windows")


def run(binary, M, j, jp):
    out = subprocess.run([binary, str(M), str(j), str(jp)], capture_output=True, text=True, check=True).stdout
    return int(float(out.split("total mod-4")[1].strip()))


def check_count_formula(binary):
    N, h, t = 16, 8, 6
    E = [evec(T, N, t) for T in itertools.combinations(range(N), t)]
    z = [0] * h
    get = lambda P, k: P[k] if 0 <= k <= t else z
    for j, jp in odd_windows(t):
        m4 = 0
        for P in E:
            D = [u - v for u, v in zip(zmul(get(P, j), get(P, jp), h), zmul(get(P, j - 1), get(P, jp + 1), h))]
            m4 += all(c % 4 == 0 for c in D)
        assert run(binary, 8, j, jp) == m4, (j, jp, m4)
    print("(5) N = 16: the flip-operator count equals the brute-force mod-4 count on all 12 odd windows")
    want = {(0, 7): 904400, (0, 3): 28048, (2, 9): 568272, (3, 6): 28048, (4, 7): 28048, (5, 8): 23056,
            (1, 10): 11440, (6, 7): 11440, (0, 5): 11440}
    for (j, jp), v in want.items():
        assert run(binary, 16, j, jp) == v, (j, jp)
    print("(5) N = 32: the flip-operator count reproduces the nine mod-4 counts of CA5(c)")


def check_coset_family():
    N, t = 32, 14
    rng = random.Random(2)
    for _ in range(20):
        c = rng.randrange(4)
        coset = [c + 4 * k for k in range(8)]
        rest = rng.sample([x for x in range(N) if x not in coset], 6)
        P = evec(coset + rest, N, t)
        assert not any(P[7])
    fam = 4 * comb(24, 6)
    assert fam == 538384 and fam // comb(16, 7) == 47
    print("(6) N = 32: e_7 vanishes on (mu_8-coset) u (6 points); family size 4 C(24,6) = %d = 47.06 C(16,7)" % fam)


def check_generic_kernels():
    for M, nmin, nwin, kmax in ((16, 8, 24, 12), (32, 32, 112, 26), (64, 128, 480, 54)):
        t = M - 2
        res = {}
        for j, jp in odd_windows(t):
            c = C0_poly(t, j, jp)
            if sum(c.values()) % 2:
                continue
            cols = []
            for r in range(M):
                v = 0
                for m, b in c.items():
                    if b:
                        v ^= rot(1, (m * r) % M, M)
                cols.append(v)
            res[(j, jp)] = M - rankF2(cols)
        low = 2 * (M.bit_length() - 1) - 1
        assert len(res) == nwin and min(res.values()) == low and max(res.values()) == kmax
        assert sum(1 for v in res.values() if v == low) == nmin
        if M == 16:
            assert res[(0, 3)] == res[(3, 6)] == res[(4, 7)] == low and res[(0, 7)] == 12
        print("(7) N = %d: generic kernel dim ker l0 = 2log2 M - 1 = %d on %d of %d kappa = 0 windows; largest %d" % (2 * M, low, nmin, nwin, kmax))


if __name__ == "__main__":
    check_newton_and_flip()
    check_kappas()
    check_injectivity()
    with tempfile.TemporaryDirectory() as tmp:
        binary = os.path.join(tmp, "cA04_z4count")
        subprocess.run(["gcc", "-O3", "-o", binary, os.path.join(HERE, "cA04_z4count.c")], check=True)
        check_count_formula(binary)
    check_coset_family()
    check_generic_kernels()
    print("cA04: all claims hold.")
