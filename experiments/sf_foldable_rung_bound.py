"""Foldable certificates at a bracket-entry rung: Theorem 9's bound is one binomial, not a sum.

Harness for notes/THE_SECTION_FREE_PRIZE_STATEMENT_20261002.md (section 4).  Stdlib + numpy, exact in F_p,
p = 1179649 = 9*2^17 + 1.  Runtime about 5 minutes.

Setting (notes/THE_SECTION_FREE_FRAME_20260918.md section 1 and Theorem 9).  RS[F, mu_n, k], N = n - k, rung a,
t = N - a.  A line is a pair of syndromes u, w in F^N.  A t-set T pierces the line at gamma iff the 2 x a matrix
[<X^r L_T, u>; <X^r L_T, w>]_{r<a} has rank 1 with the w-row nonzero, and then gamma = -A_r/B_r (rank 0 is
correlated agreement and is excluded).  Tower masses: alpha_i = number of unpaired points of T^(2^i) in
mu_(n/2^i), f_mu(T) = sum_{i<mu} 2^i alpha_i.  Theorem 9: if a - f_mu(T) >= M = 2^mu, the certificate of T is
a function of T^M at folded rung (a - f_mu)/M.

Claims asserted:
  C1  [P]  arithmetic: at a bracket-entry rung a = M + 1 every foldable set (f_mu <= a - M = 1) has f_mu = 1 and
           folded rung exactly 1, so the foldable certificates of ANY line number at most C(n/M, N/M - 1);
           at the prize (n, N, M) = (2^20, 2^19, 2^13) this is C(128, 63) = 2^124.149, below the allowance
           eps* r = 2^126.857 at BLS12-381 by 2.708 bits, whereas the summed form sum_{a^>=1} C(128, 64 - a^)
           = 2^126.895 is 0.038 bits above it.
  C2  [T]  exact check of C1's bound (C(n/M, N/M - 1)) on every sparse line u = d_i + z d_j, w = d_k (+ z' d_l)
           at (n,N,a,M) = (16,8,5,4), (16,8,3,2) (z in mu_16, z' in mu_8: 103936 lines each) and (32,8,5,4)
           (z in mu_16, z' in mu_4: 53760 lines).  Gating run: max foldable 4 = bound, 19 of 56, 4 of 8.
  C3  [T]  on the same lines the non-foldable sets (f_mu >= 2) also carry certificates: the residue of the
           section-free statement is non-empty already at n = 16.
"""
import itertools, random
from math import comb, log2
import numpy as np

P = 1179649
BLS_R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001


def c1_arithmetic():
    n, N, M = 2 ** 20, 2 ** 19, 2 ** 13
    a = M + 1
    t = N - a
    # f = 0 would need t = 0 mod M; f = 1 needs (a - 1) / M = 1 at every halving
    assert t % M != 0 and (a - 1) % M == 0
    nh, Nh = n // M, N // M
    one = log2(comb(nh, Nh - 1))
    summed = log2(sum(comb(nh, Nh - h) for h in range(1, Nh + 1)))
    allow = log2(BLS_R) - 128
    assert abs(one - 124.149) < 1e-3 and abs(summed - 126.895) < 1e-3 and abs(allow - 126.857) < 1e-3
    assert abs((allow - one) - 2.708) < 1e-3 and abs((summed - allow) - 0.038) < 1e-3
    room = log2(2 ** allow - comb(nh, Nh - 1))
    assert abs(room - 126.617) < 1e-3
    print(f"C1 PASS  foldable at 8193 <= C(128,63) = 2^{one:.3f}; summed form 2^{summed:.3f}; "
          f"allowance 2^{allow:.3f}; room for the residue 2^{room:.3f}")


def root_of_unity(n):
    g = 2
    while True:
        w = pow(g, (P - 1) // n, P)
        if pow(w, n // 2, P) != 1:
            return w
        g += 1


def locators(n, t):
    w = root_of_unity(n)
    pts = [pow(w, i, P) for i in range(n)]
    Ts = list(itertools.combinations(range(n), t))
    E = np.zeros((len(Ts), t + 1), dtype=np.int64)
    for r, T in enumerate(Ts):
        c = [1]                                 # coefficients of prod (X - x), low degree first
        for i in T:
            x = pts[i]
            c = [((c[j - 1] if j > 0 else 0) - x * (c[j] if j < len(c) else 0)) % P for j in range(len(c) + 1)]
        E[r] = c
    return Ts, E


def tower_mass(T, n, mu):
    S, m, f = set(T), n, 0
    for i in range(mu):
        h = m // 2
        f += (1 << i) * sum(1 for e in S if (e + h) % m not in S)
        S, m = {e % h for e in S}, h
    return f


INV = None


def certificates(E, u, w, a):
    """Map set index -> certificate, vectorized over all t-sets."""
    global INV
    if INV is None:
        INV = np.ones(P, dtype=np.int64)
        INV[1:] = [pow(x, P - 2, P) for x in range(1, P)]
    t1 = E.shape[1]
    U = np.array([[u[j + r] for r in range(a)] for j in range(t1)], dtype=np.int64)
    W = np.array([[w[j + r] for r in range(a)] for j in range(t1)], dtype=np.int64)
    A, B = (E @ U) % P, (E @ W) % P        # entries < t1 * P^2 < 2^63
    nz = B != 0
    rows = np.nonzero(nz.any(axis=1))[0]
    if len(rows) == 0:
        return {}
    r = nz[rows].argmax(axis=1)
    g = (-A[rows, r] * INV[B[rows, r]]) % P
    ok = ~(((A[rows] + g[:, None] * B[rows]) % P).any(axis=1))
    return dict(zip(rows[ok].tolist(), g[ok].tolist()))


def sparse_lines(n, N, step=1):
    """u = d_i + z d_j, w = d_k + z' d_l (or d_k), z in mu_n, z' in mu_(n/2): sparse syndromes, the shape of the
    corpus's census-bearing lines (O026 section 115: u = d_M - d_(N-M), w = d_0).  At n = 32 (step 2) z runs over
    mu_16 and z' over mu_4."""
    w0 = root_of_unity(n)
    pw = [pow(w0, e, P) for e in range(n)]
    for i, j in itertools.combinations(range(N), 2):
        for c in range(0, n, step):
            u = [0] * N
            u[i], u[j] = 1, pw[c]
            for k in range(N):
                w = [0] * N
                w[k] = 1
                yield u, w
                for l in range(k + 1, N):
                    for c2 in range(0, n, 2 * step * step):
                        w2 = list(w)
                        w2[l] = pw[c2]
                        yield u, w2


def c2_c3():
    for (n, N, a, M) in [(16, 8, 5, 4), (16, 8, 3, 2), (32, 8, 5, 4)]:
        t, mu = N - a, M.bit_length() - 1
        assert a == M + 1
        Ts, E = locators(n, t)
        fold = np.array([tower_mass(T, n, mu) <= a - M for T in Ts])
        bound = comb(n // M, N // M - 1)
        bf = br = lines = 0
        for u, w in sparse_lines(n, N, 1 if n == 16 else 2):
            cert = certificates(E, u, w, a)
            lines += 1
            fc = {g for i, g in cert.items() if fold[i]}
            rc = {g for i, g in cert.items() if not fold[i]}
            assert len(fc) <= bound, (n, N, a, len(fc), bound)
            bf, br = max(bf, len(fc)), max(br, len(rc))
        assert bf > 0 and br > 0
        print(f"C2 PASS  (n,N,a,M)=({n},{N},{a},{M}), {lines} sparse lines: foldable certificates <= "
              f"C({n // M},{N // M - 1}) = {bound}, max seen {bf}")
        print(f"C3 PASS  non-foldable certificates on the same lines: max {br}")


if __name__ == "__main__":
    c1_arithmetic()
    c2_c3()
    print("ALL PASS")
