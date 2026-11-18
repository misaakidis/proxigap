"""Split-bialgebra tomography, co-syndrome gap calculus, and Graeffe-Bezout descent
(notes/SPLIT_BIALGEBRA_COSYNDROME_CALCULUS_20261118.md; sparse-syndrome note section 13;
scroll note section 71).

Stdlib + numpy only; exact modular and integer arithmetic.

Claims asserted:
  1. [P]/[T] Dyadic fiber-rank tomography (Theorem 1): for N = 2^n, M = 2^r | N, s = N/M,
     identifying F_p^{mu_N} with prod_{y in mu_s} F_p[T]/(T^M - y) makes RS[mu_N, k] the
     untwisted M-interleaving RS[mu_s, k/M]^M (when M | k) and expresses Hamming weight as
     wt(w) = sum_{y in mu_s} rank C_{M, y}(w(y)) iff N | p - 1. Checked across all M in
     {1, 2, 4, 8, 16} on mu_16 subset F_97 (400 words, all weights 0..16); at non-split
     p = 41 (y of order 8, non-square) C_{2, y} takes only ranks {0, 2}; at rate 1/2
     (M = N/2), dist(w, RS[mu_N, N/2]) = min_{a - b = 2s(w)} (rank C_+(a) + rank C_-(b)),
     checked exhaustively on all 5^4 = 625 words of F_5^{mu_4}.
  2. [P]/[T] Universal co-syndrome gap-separation & antipodal pair extractor (Theorem 2a,d):
     in Z[mu_N][X]/(X^N - 1), tilde_Lambda(X) S_W(X)^r == (-1)^r tilde_Lambda(X) S_G(X)^r
     mod (X^N - 1) for any frequency partition Z/NZ = W sqcup G and any r >= 1 (checked for
     non-interval W subset Z/16Z, r = 1..5, at p = 97 and 65537). The sign-twisted product
     S(X) S(-X) mod (X^N - 1) vanishes identically on pair-free supports and on mixed
     supports is purely even and annihilated by the degree-d_2 pair locator in X^2.
  3. [P]/[T] Stacked co-syndrome Hankel matrix beyond half the minimum distance (Theorem 2b):
     stacking r = 1, 2 clean-zone rows [r(k-1)+1, N-1-e] builds R x (e+1) matrices of rank
     <= e on V_e and generic rank e + 1 at (N, k, e) = (16, 4, 6), (32, 8, 12), (32, 8, 13)
     (unique-decoding radii 5 and 11), yielding integral invariants of degrees 8, 14, 17,
     and bounding 6-close challenges on adversarial lines of RS[F_97, mu_16, 4] by degree 8.
  4. [X]/[P]/[T] Correction and completion of the D = 2e first-degree conjecture (Theorem 2c):
     the conjectured d_0 = k + 3 of notes/SPARSE_SYNDROME_IDEAL_20261114.md section 7 fails
     when e >= k + 2: at (N, D, e, k) = (16, 12, 6, 4), (I_6)_d = 0 for all d <= 7 = k + 3
     across all 16 rotation weights, while at d = 8 = e + 2 the explicit quadratic co-syndrome
     forms Phi_J^(2)(s) = [X^J](tilde_Lambda(s; X) S_W(X)^2 mod (X^N - 1)) give
     3e - N + 1 = 3 independent forms (weights 3, 4, 5). Likewise 3e - N + 1 = 2, 6, 5 forms
     at (8, 6, 3), (16, 14, 7), (32, 24, 12); at (8, 6, 3) the exact 28-term integer quintic
     equals Phi_3^(2)(s) identically in Z[s_2, ..., s_7].
  5. [P]/[T] Boundary twist congruence & Graeffe-Bezout dyadic descent (Theorem 3):
     in Z[mu_N][X], Lambda_rev(X) S_W(X) = X^k P_L(X) - X^N P_R(X) with deg P_{L,R} <= e - 1,
     so A_L(Z) == Z^k A_R(Z) mod Lambda_0(Z). Multiplying by Lambda_0(-Z) halves even k -> k/2
     uniformly across singletons and antipodal pairs without case splits, and G^n(Lambda_0)(U)
     terminates at c_e^{2^n} (U - 1)^e.

Runtime: about 2 minutes.
"""
from itertools import combinations, combinations_with_replacement
import numpy as np


def rank_mod(M, p, blk=64):
    if M.size == 0:
        return 0
    A = M.astype(np.int64) % p
    rows, cols = A.shape
    if cols < 200 or p > 4000:
        r = 0
        for c in range(cols):
            nz = np.nonzero(A[r:, c])[0]
            if not len(nz):
                continue
            piv = r + int(nz[0])
            if piv != r:
                A[[r, piv]] = A[[piv, r]]
            inv = pow(int(A[r, c]), -1, p)
            A[r, c:] = (A[r, c:] * inv) % p
            below = np.nonzero(A[r + 1:, c])[0] + (r + 1)
            if len(below):
                A[below, c:] = (A[below, c:] - A[below, c:c + 1] * A[r:r + 1, c:]) % p
            r += 1
        return r

    # Fast exact blocked elimination via float64 BLAS (exact since blk * (p-1)^2 < 2^53)
    r = 0
    c0 = 0
    while c0 < cols and r < rows:
        c1 = min(c0 + blk, cols)
        r0 = r
        piv_cols = []
        for c in range(c0, c1):
            nz = np.nonzero(A[r:, c])[0]
            if not len(nz):
                continue
            piv = r + int(nz[0])
            if piv != r:
                A[[r, piv]] = A[[piv, r]]
            # Left-looking update of the single row A[r, c1:] from earlier pivots in this panel
            if piv_cols and c1 < cols:
                A[r, c1:] = (A[r, c1:] - (A[r, piv_cols] @ A[r0:r, c1:])) % p
            inv = pow(int(A[r, c]), -1, p)
            A[r, c:] = (A[r, c:] * inv) % p
            # Update panel columns c+1..c1 below row r, keeping column c intact as multiplier!
            below = np.nonzero(A[r + 1:, c])[0] + (r + 1)
            if len(below) and c + 1 < c1:
                A[below, c + 1:c1] = (A[below, c + 1:c1] - A[below, c:c + 1] * A[r:r + 1, c + 1:c1]) % p
            piv_cols.append(c)
            r += 1
        if piv_cols and c1 < cols and r < rows:
            F = A[r:, piv_cols].astype(np.float64)
            U = A[r0:r, c1:].astype(np.float64)
            A[r:, c1:] = (A[r:, c1:] - np.rint(F @ U).astype(np.int64)) % p
        c0 = c1
    return r


def det_mod(M, p):
    A = M.astype(np.int64) % p
    n = A.shape[0]
    det = 1
    for i in range(n):
        nz = np.nonzero(A[i:, i])[0]
        if not len(nz):
            return 0
        piv = i + int(nz[0])
        if piv != i:
            A[[i, piv]] = A[[piv, i]]
            det = (-det) % p
        det = (det * int(A[i, i])) % p
        inv = pow(int(A[i, i]), -1, p)
        below = np.nonzero(A[i + 1:, i])[0] + (i + 1)
        if len(below):
            fac = (A[below, i:i + 1] * inv) % p
            A[below, i:] = (A[below, i:] - fac * A[i:i + 1, i:]) % p
    return det


def y_circulant(vec, y, p):
    M = len(vec)
    C = np.zeros((M, M), dtype=np.int64)
    for col in range(M):
        for j in range(M):
            if col + j < M:
                C[col + j, col] = (C[col + j, col] + int(vec[j])) % p
            else:
                C[col + j - M, col] = (C[col + j - M, col] + y * int(vec[j])) % p
    return C


# ---------------------------------------------------------------------------
# Claim 1: Dyadic fiber-rank tomography & circulant-negacyclic duality
# ---------------------------------------------------------------------------
def verify_claim_1():
    N, p = 16, 97
    zeta = pow(5, (p - 1) // N, p)
    assert pow(zeta, N // 2, p) == p - 1
    pts = np.array([pow(zeta, i, p) for i in range(N)], dtype=np.int64)
    rng = np.random.default_rng(20261118)

    for r in range(5):
        M = 1 << r
        s = N // M
        pts_s = np.array([pow(int(zeta), M * i, p) for i in range(s)], dtype=np.int64)

        # Check untwisted RS interleaving when M | k (take k = 8 when M <= 8)
        if M <= 8:
            k = 8
            ks = k // M
            coeffs = rng.integers(0, p, size=k, dtype=np.int64)
            cw = np.array(
                [sum(int(coeffs[d]) * pow(int(x), d, p) for d in range(k)) % p for x in pts],
                dtype=np.int64,
            )
            for j in range(M):
                sec_expected = np.array(
                    [sum(int(coeffs[j + M * q]) * pow(int(y), q, p) for q in range(ks)) % p for y in pts_s],
                    dtype=np.int64,
                )
                # Check sector reconstruction reproduces cw
                if j == 0:
                    recon = np.zeros(N, dtype=np.int64)
                for i in range(N):
                    recon[i] = (recon[i] + pow(int(pts[i]), j, p) * int(sec_expected[i % s])) % p
            assert np.array_equal(cw, recon)

        # Check wt(w) == sum_{y in mu_s} rank C_{M, y}(w(y)) across 80 words per depth
        for trial in range(80):
            wt_target = trial % (N + 1)
            w = np.zeros(N, dtype=np.int64)
            supp = rng.choice(N, size=wt_target, replace=False)
            w[supp] = rng.integers(1, p, size=wt_target)

            total_rank = 0
            for b_idx, y in enumerate(pts_s):
                fib_idx = [b_idx + q * s for q in range(M)]
                Vf = np.array([[pow(int(pts[idx]), j, p) for j in range(M)] for idx in fib_idx], dtype=np.int64)
                Aug = np.column_stack([Vf, w[fib_idx]]) % p
                for c in range(M):
                    piv = c + int(np.nonzero(Aug[c:, c])[0][0])
                    if piv != c:
                        Aug[[c, piv]] = Aug[[piv, c]]
                    inv = pow(int(Aug[c, c]), -1, p)
                    Aug[c] = (Aug[c] * inv) % p
                    for row in range(M):
                        if row != c and Aug[row, c]:
                            Aug[row] = (Aug[row] - Aug[row, c] * Aug[c]) % p
                vec = Aug[:, M]
                C_mat = y_circulant(vec, int(y), p)
                if M == 2:
                    # Spin cone identity: det C_{2,y} = u0^2 - y u1^2 = w(x) w(-x)
                    det2 = (int(vec[0]) ** 2 - int(y) * int(vec[1]) ** 2) % p
                    prod2 = (int(w[fib_idx[0]]) * int(w[fib_idx[1]])) % p
                    assert det2 == prod2
                total_rank += rank_mod(C_mat, p)
            assert total_rank == wt_target

    # Non-split prime: p = 41 (16 does not divide 40; y of order 8 is a quadratic non-residue)
    p_ns = 41
    y_ns = pow(3, (p_ns - 1) // 8, p_ns)
    assert pow(y_ns, (p_ns - 1) // 2, p_ns) == p_ns - 1
    ranks_ns = {rank_mod(y_circulant([u0, u1], y_ns, p_ns), p_ns) for u0 in range(p_ns) for u1 in range(p_ns)}
    assert ranks_ns == {0, 2}

    # Exhaustive rate-1/2 circulant-negacyclic duality on RS[F_5, mu_4, 2] (all 625 words)
    p5 = 5
    pts4 = np.array([1, 2, 4, 3], dtype=np.int64)
    inv2 = pow(2, -1, p5)
    inv4 = pow(4, -1, p5)
    for w_int in range(p5 ** 4):
        w = np.array([(w_int // (p5 ** i)) % p5 for i in range(4)], dtype=np.int64)
        best_hd = min(
            int(np.count_nonzero((w - (c0 + c1 * pts4)) % p5))
            for c0 in range(p5)
            for c1 in range(p5)
        )
        wp = np.array([(w[0] + w[2]) * inv2 % p5, (w[0] - w[2]) * inv2 % p5], dtype=np.int64)
        wm = np.array([(w[1] + w[3]) * inv2 % p5, (w[1] - w[3]) * inv4 % p5], dtype=np.int64)
        two_s = (wp - wm) % p5
        best_rk = min(
            rank_mod(y_circulant([(b0 + two_s[0]) % p5, (b1 + two_s[1]) % p5], 1, p5), p5)
            + rank_mod(y_circulant([b0, b1], p5 - 1, p5), p5)
            for b0 in range(p5)
            for b1 in range(p5)
        )
        assert best_hd == best_rk


# ---------------------------------------------------------------------------
# Claim 2: Universal binomial gap-separation & antipodal pair extractor
# ---------------------------------------------------------------------------
def cyclic_conv_mod(A, B, p):
    N = len(A)
    out = np.zeros(N, dtype=np.int64)
    for i in range(N):
        ai = int(A[i])
        if ai:
            for j in range(N):
                bj = int(B[j])
                if bj:
                    out[(i + j) % N] = (out[(i + j) % N] + ai * bj) % p
    return out


def verify_claim_2():
    for p, gen in ((97, 5), (65537, 3)):
        N = 16
        zeta = pow(gen, (p - 1) // N, p)
        pts = [pow(zeta, i, p) for i in range(N)]
        rng = np.random.default_rng(102)

        for _ in range(10):
            W = set(rng.choice(N, size=10, replace=False).tolist())
            e = 5
            E_idx = rng.choice(N, size=e, replace=False)
            E_pts = [pts[i] for i in E_idx]
            amps = rng.integers(1, p, size=e)
            s_full = np.array(
                [sum(int(amps[q]) * pow(E_pts[q], j, p) for q in range(e)) % p for j in range(N)],
                dtype=np.int64,
            )
            SW = np.array([s_full[j] if j in W else 0 for j in range(N)], dtype=np.int64)
            SG = np.array([0 if j in W else s_full[j] for j in range(N)], dtype=np.int64)

            lam = [1]
            for x in E_pts:
                nxt = [0] * (len(lam) + 1)
                for idx, val in enumerate(lam):
                    nxt[idx] = (nxt[idx] - val * x) % p
                    nxt[idx + 1] = (nxt[idx + 1] + val) % p
                lam = nxt
            tlam = np.zeros(N, dtype=np.int64)
            for i, ci in enumerate(lam):
                tlam[(-i) % N] = (tlam[(-i) % N] + ci) % p

            PW, PG = SW.copy(), SG.copy()
            for r in range(1, 6):
                if r > 1:
                    PW = cyclic_conv_mod(PW, SW, p)
                    PG = cyclic_conv_mod(PG, SG, p)
                lhs = cyclic_conv_mod(tlam, PW, p)
                rhs = ((-1 if r % 2 else 1) * cyclic_conv_mod(tlam, PG, p)) % p
                assert np.array_equal(lhs, rhs)

        # Antipodal pair extractor S(X) S(-X) mod (X^N - 1)
        pf_idx = [i + (N // 2) * int(rng.integers(0, 2)) for i in range(N // 2)]
        pf_amps = rng.integers(1, p, size=N // 2)
        s_pf = np.array(
            [sum(int(pf_amps[q]) * pow(pts[pf_idx[q]], j, p) for q in range(N // 2)) % p for j in range(N)],
            dtype=np.int64,
        )
        s_pf_neg = np.array([s_pf[j] * (-1 if j % 2 else 1) % p for j in range(N)], dtype=np.int64)
        assert np.all(cyclic_conv_mod(s_pf, s_pf_neg, p) == 0)

        mix_idx = [1, 9, 3, 11, 0, 2, 5]  # two antipodal pairs + three singletons
        mix_amps = rng.integers(1, p, size=len(mix_idx))
        s_mix = np.array(
            [sum(int(mix_amps[q]) * pow(pts[mix_idx[q]], j, p) for q in range(len(mix_idx))) % p for j in range(N)],
            dtype=np.int64,
        )
        s_mix_neg = np.array([s_mix[j] * (-1 if j % 2 else 1) % p for j in range(N)], dtype=np.int64)
        prod_mix = cyclic_conv_mod(s_mix, s_mix_neg, p)
        assert np.all(prod_mix[1::2] == 0)
        y1, y2 = pow(pts[1], 2, p), pow(pts[3], 2, p)
        pair_lam = np.zeros(N, dtype=np.int64)
        pair_lam[0] = (y1 * y2) % p
        pair_lam[(-2) % N] = (-(y1 + y2)) % p
        pair_lam[(-4) % N] = 1
        assert np.all(cyclic_conv_mod(pair_lam, prod_mix, p) == 0)


# ---------------------------------------------------------------------------
# Claim 3: Stacked co-syndrome Hankel matrix beyond half minimum distance
# ---------------------------------------------------------------------------
def build_cosyndrome_matrix(s_win, N, k, e, p, max_r=3):
    SW = np.zeros(N, dtype=np.int64)
    SW[k:N] = s_win % p
    rows, row_degs = [], []
    Pr = SW.copy()
    for r in range(1, max_r + 1):
        if r > 1:
            Pr = cyclic_conv_mod(Pr, SW, p)
        for J in range(r * (k - 1) + 1, N - e):
            rows.append([Pr[(J + i) % N] for i in range(e + 1)])
            row_degs.append(r)
    return np.array(rows, dtype=np.int64), row_degs


def verify_claim_3():
    p = 65537
    rng = np.random.default_rng(303)
    expected = [
        (16, 4, 6, (9, 7), 8),
        (32, 8, 12, (17, 13), 14),
        (32, 8, 13, (15, 14), 17),
    ]
    for N, k, e, exp_shape, exp_deg in expected:
        D = N - k
        zeta = pow(3, (p - 1) // N, p)
        pts = np.array([pow(zeta, i, p) for i in range(N)], dtype=np.int64)
        j_idx = np.arange(k, N, dtype=np.int64)
        V = np.array([[pow(int(pts[x]), int(j), p) for j in j_idx] for x in range(N)], dtype=np.int64)

        for _ in range(8):
            E = rng.choice(N, size=e, replace=False)
            amps = rng.integers(1, p, size=e, dtype=np.int64)
            s = (amps @ V[E]) % p
            M, rdegs = build_cosyndrome_matrix(s, N, k, e, p, max_r=3)
            assert M.shape == exp_shape
            assert rank_mod(M, p) <= e

        gen_ranks = []
        for _ in range(8):
            sg = rng.integers(0, p, size=D, dtype=np.int64)
            Mg, rdegs = build_cosyndrome_matrix(sg, N, k, e, p, max_r=3)
            gen_ranks.append(rank_mod(Mg, p))
        assert max(gen_ranks) == e + 1
        assert sum(sorted(rdegs)[:e + 1]) == exp_deg

    # Direct root bound on a pencil in RS[F_97, mu_16, 4] at e = 6 (past unique decoding 5)
    p97 = 97
    N, k, e = 16, 4, 6
    D = N - k
    z16 = pow(5, (p97 - 1) // N, p97)
    pts16 = np.array([pow(z16, i, p97) for i in range(N)], dtype=np.int64)
    j_idx = np.arange(k, N, dtype=np.int64)
    V16 = np.array([[pow(int(pts16[x]), int(j), p97) for j in j_idx] for x in range(N)], dtype=np.int64)
    # Plant two 6-sparse syndromes at z = 1 and z = 2 with disjoint 6-supports so line is outside V_6
    s_at_1 = (np.array([1, 2, 3, 4, 5, 6], dtype=np.int64) @ V16[[0, 1, 2, 3, 4, 5]]) % p97
    s_at_2 = (np.array([2, 1, 4, 3, 6, 5], dtype=np.int64) @ V16[[6, 7, 8, 9, 10, 11]]) % p97
    s1 = (s_at_2 - s_at_1) % p97
    s0 = (s_at_1 - s1) % p97
    # Rows 0..5 (r=1, deg 1) + row 6 (r=2, deg 2) => 7x7 minor of degree 6*1 + 1*2 = 8!
    vals = []
    for z in range(p97):
        sz = (s0 + z * s1) % p97
        Mz, rdegs = build_cosyndrome_matrix(sz, N, k, e, p97, max_r=2)
        vals.append(det_mod(Mz[:7, :], p97))
    vals = np.array(vals, dtype=np.int64)
    assert vals[1] == 0 and vals[2] == 0
    assert np.any(vals != 0)
    assert int(np.sum(vals == 0)) <= 8
    # Verify polynomial degree <= 8 via 9th finite difference mod 97!
    diff9 = vals.copy()
    for _ in range(9):
        diff9 = (diff9[1:] - diff9[:-1]) % p97
    assert np.all(diff9 == 0)


# ---------------------------------------------------------------------------
# Claim 4: Refutation of d_0 = k + 3 for e >= k + 2 and quadratic formula
# ---------------------------------------------------------------------------
def verify_claim_4():
    # Part A: Rigorous proof that (I_6)_7 = 0 at (N=16, D=12, e=6, k=4) across all 16 weights!
    # Use small prime p = 97 (16 | 96) with chunked int64 elimination so all 16 weights finish in ~3s.
    p97 = 97
    N, D, e, k, d = 16, 12, 6, 4, 7
    z16 = pow(5, (p97 - 1) // N, p97)
    pts16 = np.array([pow(z16, i, p97) for i in range(N)], dtype=np.int64)
    j_idx = np.arange(k, N, dtype=np.int64)
    V16 = np.array([[pow(int(pts16[x]), int(j), p97) for j in j_idx] for x in range(N)], dtype=np.int64)

    mons_by_wt = [[] for _ in range(N)]
    for comb in combinations_with_replacement(range(D), d):
        wt = int(sum(j_idx[i] for i in comb) % N)
        mons_by_wt[wt].append(comb)
    max_m = max(len(m) for m in mons_by_wt)
    n_samp = max_m + 20
    rng = np.random.default_rng(404)
    E_idx = np.array([rng.choice(N, size=e, replace=False) for _ in range(n_samp)])
    amps = rng.integers(1, p97, size=(n_samp, e), dtype=np.int64)
    svals = np.einsum("se,sed->sd", amps, V16[E_idx]) % p97

    for wt in range(N):
        comb_arr = np.array(mons_by_wt[wt], dtype=np.int64)
        M = np.ones((n_samp, len(comb_arr)), dtype=np.int64)
        for step in range(d):
            M = (M * svals[:, comb_arr[:, step]]) % p97
        assert rank_mod(M, p97) == len(comb_arr), f"unexpected form at d=7, wt={wt}"

    # Part B: Verify 3e - N + 1 quadratic co-syndrome forms Phi_J^(2)(s) at d = e + 2
    p = 65537
    cases = [
        (8, 3, 2),    # 3*3 - 8 + 1 = 2 forms at d = 5
        (16, 6, 3),   # 3*6 - 16 + 1 = 3 forms at d = 8
        (16, 7, 6),   # 3*7 - 16 + 1 = 6 forms at d = 9
        (32, 12, 5),  # 3*12 - 32 + 1 = 5 forms at d = 14
    ]
    for N_c, e_c, exp_count in cases:
        D_c = 2 * e_c
        k_c = N_c - D_c
        assert 3 * e_c - N_c + 1 == exp_count
        J_list = list(range(2 * k_c - 1, N_c - e_c))
        assert len(J_list) == exp_count

        zc = pow(3, (p - 1) // N_c, p)
        ptsc = np.array([pow(zc, i, p) for i in range(N_c)], dtype=np.int64)
        jc = np.arange(k_c, N_c, dtype=np.int64)
        Vc = np.array([[pow(int(ptsc[x]), int(j), p) for j in jc] for x in range(N_c)], dtype=np.int64)

        def eval_forms(s_vec):
            H = np.array([[s_vec[r + col] for col in range(e_c + 1)] for r in range(e_c)], dtype=np.int64)
            c = [((-1) ** (e_c - i) * det_mod(np.delete(H, i, axis=1), p)) % p for i in range(e_c + 1)]
            SW = np.zeros(N_c, dtype=np.int64)
            SW[k_c:N_c] = s_vec % p
            SW2 = cyclic_conv_mod(SW, SW, p)
            return [sum(c[i] * int(SW2[(J + i) % N_c]) for i in range(e_c + 1)) % p for J in J_list]

        # Must vanish on V_{e_c}
        for _ in range(10):
            E = rng.choice(N_c, size=e_c, replace=False)
            am = rng.integers(1, p, size=e_c, dtype=np.int64)
            sv = (am @ Vc[E]) % p
            assert all(val == 0 for val in eval_forms(sv))

        # Must have full rank exp_count on generic syndromes
        G_evals = np.array([eval_forms(rng.integers(0, p, size=D_c, dtype=np.int64)) for _ in range(exp_count + 8)], dtype=np.int64)
        assert rank_mod(G_evals, p) == exp_count

    # Part C: Exact integer identity at (8, 6, 3): Phi_3^(2)(s) == F_5 identically in Z[s_2..s_7]!
    for _ in range(25):
        s = rng.integers(0, p, size=6, dtype=np.int64)
        s2, s3, s4, s5, s6, s7 = [int(x) for x in s]
        F5 = (
            s2**3 * s5 * s7 - s2**3 * s6**2 - 3 * s2**2 * s3 * s4 * s7 + 3 * s2**2 * s3 * s5 * s6
            + 3 * s2**2 * s4**2 * s6 - 3 * s2**2 * s4 * s5**2 + 2 * s2 * s3**3 * s7 - 3 * s2 * s3**2 * s4 * s6
            - 3 * s2 * s3**2 * s5**2 + 6 * s2 * s3 * s4**2 * s5 - 2 * s2 * s4**4 - s2 * s4 * s6 * s7**2
            + s2 * s5**2 * s7**2 + s2 * s5 * s6**2 * s7 - s2 * s6**4 - s3**4 * s6 + 2 * s3**3 * s4 * s5
            - s3**2 * s4**3 + s3**2 * s6 * s7**2 - 2 * s3 * s4 * s5 * s7**2 - s3 * s4 * s6**2 * s7
            - 2 * s3 * s5**2 * s6 * s7 + 3 * s3 * s5 * s6**3 + s4**3 * s7**2 + 2 * s4**2 * s5 * s6 * s7
            + s4**2 * s6**3 - 5 * s4 * s5**2 * s6**2 + 2 * s5**4 * s6
        ) % p
        H = np.array([[s2, s3, s4, s5], [s3, s4, s5, s6], [s4, s5, s6, s7]], dtype=np.int64)
        c = [((-1) ** (3 - i) * det_mod(np.delete(H, i, axis=1), p)) % p for i in range(4)]
        SW = np.array([0, 0, s2, s3, s4, s5, s6, s7], dtype=np.int64)
        SW2 = cyclic_conv_mod(SW, SW, p)
        phi3 = sum(c[i] * int(SW2[(3 + i) % 8]) for i in range(4)) % p
        row2 = (s4 * c[0] + s5 * c[1] + s6 * c[2] + s7 * c[3]) % p
        assert row2 == 0
        assert phi3 == F5


# ---------------------------------------------------------------------------
# Claim 5: Boundary twist congruence & Graeffe-Bezout dyadic descent
# ---------------------------------------------------------------------------
def poly_mul(A, B, p):
    out = np.zeros(len(A) + len(B) - 1, dtype=np.int64)
    for i, a in enumerate(A):
        if a:
            out[i:i + len(B)] = (out[i:i + len(B)] + int(a) * B) % p
    return out


def poly_mod(A, B, p):
    R = A.copy() % p
    degB = len(B) - 1
    while degB > 0 and B[degB] == 0:
        degB -= 1
    inv_lead = pow(int(B[degB]), -1, p)
    for degR in range(len(R) - 1, degB - 1, -1):
        if R[degR] != 0:
            fac = int(R[degR]) * inv_lead % p
            shift = degR - degB
            R[shift:shift + degB + 1] = (R[shift:shift + degB + 1] - fac * B[:degB + 1]) % p
    return R[:degB]


def verify_claim_5():
    p = 65537
    N, k, e = 16, 8, 5
    zeta = pow(3, (p - 1) // N, p)
    pts = [pow(zeta, i, p) for i in range(N)]
    rng = np.random.default_rng(505)

    # Test pure singletons, pure antipodal pairs (e=4), and mixed supports (e=5)
    supports = [
        [0, 1, 2, 3, 5],          # pair-free singletons
        [1, 9, 3, 11],            # pure antipodal pairs
        [1, 9, 0, 3, 6],          # mixed pair + singletons
    ] + [rng.choice(N, size=e, replace=False).tolist() for _ in range(15)]

    for E_idx in supports:
        ec = len(E_idx)
        E_pts = [pts[i] for i in E_idx]
        amps = rng.integers(1, p, size=ec)
        SW = np.zeros(N, dtype=np.int64)
        for j in range(k, N):
            SW[j] = sum(int(amps[q]) * pow(E_pts[q], j, p) for q in range(ec)) % p

        Lam = np.array([1], dtype=np.int64)
        for x in E_pts:
            Lam = poly_mul(Lam, np.array([(-x) % p, 1], dtype=np.int64), p)
        Lam_rev = Lam[::-1].copy()

        prod = poly_mul(Lam_rev, SW, p)
        assert np.all(prod[:k] == 0)
        assert np.all(prod[k + ec:N] == 0)
        PL = prod[k:k + ec]
        PR = (-prod[N:N + ec]) % p
        AL, AR = PL[::-1].copy(), PR[::-1].copy()

        Zk = np.zeros(k + 1, dtype=np.int64)
        Zk[k] = 1
        ZkAR = poly_mul(Zk, AR, p)
        diff0 = np.zeros(max(len(AL), len(ZkAR)), dtype=np.int64)
        diff0[:len(AL)] = AL
        diff0[:len(ZkAR)] = (diff0[:len(ZkAR)] - ZkAR) % p
        assert np.all(poly_mod(diff0, Lam, p) == 0)

        cur_Lam, cur_AL, cur_AR, cur_k = Lam.copy(), AL.copy(), AR.copy(), k
        for _ in range(4):
            signs = np.array([(-1) ** i % p for i in range(len(cur_Lam))], dtype=np.int64)
            Lam_neg = (cur_Lam * signs) % p
            prod_L = poly_mul(cur_Lam, Lam_neg, p)
            assert np.all(prod_L[1::2] == 0)
            next_Lam = (prod_L[0::2] * ((-1) ** ec % p)) % p

            if cur_k % 2 == 0:
                TL = poly_mul(cur_AL, Lam_neg, p)
                TR = poly_mul(cur_AR, Lam_neg, p)
                cur_k //= 2
                Yk = np.zeros(cur_k + 1, dtype=np.int64)
                Yk[cur_k] = 1
                for A_half, B_half in ((TL[0::2], TR[0::2]), (TL[1::2], TR[1::2])):
                    rhs = poly_mul(Yk, B_half, p)
                    df = np.zeros(max(len(A_half), len(rhs)), dtype=np.int64)
                    df[:len(A_half)] = A_half
                    df[:len(rhs)] = (df[:len(rhs)] - rhs) % p
                    assert np.all(poly_mod(df, next_Lam, p) == 0)
                cur_AL = poly_mod(TL[0::2], next_Lam, p)
                cur_AR = poly_mod(TR[0::2], next_Lam, p)
            cur_Lam = next_Lam

        target_bottom = np.array([1], dtype=np.int64)
        for _ in range(ec):
            target_bottom = poly_mul(target_bottom, np.array([p - 1, 1], dtype=np.int64), p)
        assert np.array_equal(cur_Lam, target_bottom)


if __name__ == "__main__":
    verify_claim_1()
    print("Claim 1 (Dyadic fiber-rank tomography & split-prime necessity): PASS", flush=True)
    verify_claim_2()
    print("Claim 2 (Universal binomial gap-separation & antipodal pair extractor): PASS", flush=True)
    verify_claim_3()
    print("Claim 3 (Stacked co-syndrome Hankel matrix & line root bound): PASS", flush=True)
    verify_claim_4()
    print("Claim 4 (Refutation of d_0 = k+3 for e >= k+2 & exact quadratic invariants): PASS", flush=True)
    verify_claim_5()
    print("Claim 5 (Boundary twist congruence & Graeffe-Bezout dyadic descent): PASS", flush=True)
    print("PASS")
